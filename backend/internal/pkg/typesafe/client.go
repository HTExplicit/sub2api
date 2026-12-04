package typesafe

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math"
	"net/http"
	"net/url"
	"strings"
)

const (
	DefaultBaseURL = "https://api.typesafe.ai"
	SystemOnePath  = "/v1/systemone"
	JevLatestModel = "jev-latest"
)

type Question struct {
	Type         string `json:"type"`
	Instructions string `json:"instructions"`
}

type Request struct {
	Model         string              `json:"model"`
	State         string              `json:"state"`
	Questions     map[string]Question `json:"questions"`
	QuestionsJSON json.RawMessage     `json:"-"`
}

type rawQuestionsRequest struct {
	Model     string          `json:"model"`
	State     string          `json:"state"`
	Questions json.RawMessage `json:"questions"`
}

type Result struct {
	Model  string
	Scores map[string]float64
	Usage  Usage
}

type Usage struct {
	InputTokens  int `json:"input_tokens"`
	OutputTokens int `json:"output_tokens"`
}

type SystemOneResponse struct {
	Body  []byte
	Model string
	Usage Usage
}

func NewSystemOneRequest(ctx context.Context, baseURL, key string, body []byte) (*http.Request, error) {
	endpoint, err := url.JoinPath(strings.TrimRight(baseURL, "/"), SystemOnePath)
	if err != nil {
		return nil, errors.New("typesafe invalid endpoint")
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodPost, endpoint, bytes.NewReader(body))
	if err != nil {
		return nil, errors.New("typesafe invalid request")
	}
	req.Header.Set("Authorization", "Bearer "+key)
	req.Header.Set("Content-Type", "application/json")
	return req, nil
}

// MaxSystemOneResponseBytes bounds a buffered System One response body.
const MaxSystemOneResponseBytes = 4 << 20

var ErrSystemOneResponseTooLarge = errors.New("typesafe response exceeds size limit")

// SystemOneResponseError is a response DecodeSystemOneResponse read but did not
// accept. Error and Unwrap give the bare reason. Body is what was read of the
// response, for the caller's own record; it is never part of the message.
type SystemOneResponseError struct {
	Err  error
	Body []byte
}

func (e *SystemOneResponseError) Error() string { return e.Err.Error() }
func (e *SystemOneResponseError) Unwrap() error { return e.Err }

func DecodeSystemOneResponse(r io.Reader) (*SystemOneResponse, error) {
	body, err := io.ReadAll(io.LimitReader(r, MaxSystemOneResponseBytes+1))
	if err != nil {
		return nil, &SystemOneResponseError{Err: errors.New("typesafe invalid response"), Body: body}
	}
	// A truncated body would otherwise surface as a misleading "invalid JSON".
	if len(body) > MaxSystemOneResponseBytes {
		return nil, &SystemOneResponseError{Err: ErrSystemOneResponseTooLarge, Body: body}
	}
	if !json.Valid(body) {
		return nil, &SystemOneResponseError{Err: errors.New("typesafe invalid response"), Body: body}
	}
	var envelope map[string]json.RawMessage
	if err := json.Unmarshal(body, &envelope); err != nil || envelope == nil {
		return nil, &SystemOneResponseError{Err: errors.New("typesafe invalid response"), Body: body}
	}
	// The upstream already answered (and charged); an unexpected model or usage
	// shape must not discard the answer, so both are decoded leniently.
	var model string
	_ = json.Unmarshal(envelope["model"], &model)
	var usage map[string]json.RawMessage
	_ = json.Unmarshal(envelope["usage"], &usage)
	return &SystemOneResponse{
		Body:  body,
		Model: model,
		Usage: Usage{
			InputTokens:  systemOneTokenCount(usage["input_tokens"]),
			OutputTokens: systemOneTokenCount(usage["output_tokens"]),
		},
	}, nil
}

// maxSystemOneTokenCount bounds a reported token count before int conversion.
const maxSystemOneTokenCount = 1 << 40

// systemOneTokenCount accepts integer, float, or numeric-string token counts.
func systemOneTokenCount(raw json.RawMessage) int {
	raw = bytes.TrimSpace(raw)
	if len(raw) == 0 {
		return 0
	}
	if raw[0] == '"' {
		var text string
		if json.Unmarshal(raw, &text) != nil {
			return 0
		}
		raw = json.RawMessage(strings.TrimSpace(text))
	}
	var number json.Number
	if json.Unmarshal(raw, &number) != nil {
		return 0
	}
	value, err := number.Float64()
	if err != nil || math.IsNaN(value) || value <= 0 {
		return 0
	}
	if value > maxSystemOneTokenCount {
		value = maxSystemOneTokenCount
	}
	return int(math.Round(value))
}

// Evaluate performs one attempt. The caller owns timeouts, retries and key rotation.
func Evaluate(ctx context.Context, client *http.Client, baseURL, key string, input Request) (*Result, int, error) {
	var (
		body []byte
		err  error
	)
	if len(input.QuestionsJSON) > 0 {
		body, err = json.Marshal(rawQuestionsRequest{
			Model:     input.Model,
			State:     input.State,
			Questions: input.QuestionsJSON,
		})
	} else {
		body, err = json.Marshal(input)
	}
	if err != nil {
		return nil, 0, errors.New("typesafe invalid request")
	}
	req, err := NewSystemOneRequest(ctx, baseURL, key, body)
	if err != nil {
		return nil, 0, err
	}
	resp, err := client.Do(req)
	if err != nil {
		if ctx.Err() != nil {
			return nil, 0, ctx.Err()
		}
		return nil, 0, errors.New("typesafe transport unavailable")
	}
	defer func() { _ = resp.Body.Close() }()
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		_, _ = io.Copy(io.Discard, io.LimitReader(resp.Body, 4096))
		// Do not log provider error bodies: they may echo user input or credentials.
		return nil, resp.StatusCode, fmt.Errorf("typesafe API status %d", resp.StatusCode)
	}
	const maxEvalRespBytes = 1 << 20
	respBytes, err := io.ReadAll(io.LimitReader(resp.Body, maxEvalRespBytes+1))
	if err != nil || len(respBytes) > maxEvalRespBytes {
		return nil, resp.StatusCode, errors.New("typesafe invalid response")
	}
	var out struct {
		Model   string      `json:"model"`
		Usage   Usage       `json:"usage"`
		Answers noulAnswers `json:"answers"`
	}
	if err := json.Unmarshal(respBytes, &out); err != nil || strings.TrimSpace(out.Model) == "" {
		return nil, resp.StatusCode, errors.New("typesafe invalid response")
	}
	result := &Result{Model: out.Model, Usage: out.Usage, Scores: make(map[string]float64, len(input.Questions))}
	for id := range input.Questions {
		score, err := out.Answers.score(id)
		if err != nil {
			return nil, resp.StatusCode, err
		}
		result.Scores[id] = score
	}
	return result, resp.StatusCode, nil
}

// noulAnswers is the answers object of a System One response as far as noul
// questions read it.
type noulAnswers map[string]struct {
	Type string   `json:"type"`
	Noul *float64 `json:"noul"`
}

// score is the one definition of a valid noul answer: the question was
// answered, as type "noul", with a probability between 0 and 1.
func (a noulAnswers) score(id string) (float64, error) {
	answer, ok := a[id]
	if !ok || answer.Type != "noul" || answer.Noul == nil || math.IsNaN(*answer.Noul) || math.IsInf(*answer.Noul, 0) || *answer.Noul < 0 || *answer.Noul > 1 {
		return 0, fmt.Errorf("typesafe invalid answer for %s", id)
	}
	return *answer.Noul, nil
}

// NoulScore returns the probability a System One response body gives for the
// noul question id. The answer is validated exactly as Evaluate validates it.
func NoulScore(body []byte, id string) (float64, error) {
	var out struct {
		Answers noulAnswers `json:"answers"`
	}
	if err := json.Unmarshal(body, &out); err != nil {
		return 0, errors.New("typesafe invalid response")
	}
	return out.Answers.score(id)
}
