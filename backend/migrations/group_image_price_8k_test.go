package migrations

import (
	"strings"
	"testing"

	"github.com/stretchr/testify/require"
)

func TestGroupImagePrice8KMigration(t *testing.T) {
	// The two 253 migrations are independent ledger entries.
	_, err := FS.ReadFile("253_prompt_rule_policies.sql")
	require.NoError(t, err)
	content, err := FS.ReadFile("253_group_image_price_8k.sql")
	require.NoError(t, err)
	sql := executableSQL(content)
	require.True(t, strings.HasPrefix(sql, "ALTER TABLE groups ADD COLUMN IF NOT EXISTS image_price_8k DECIMAL(20,8);"))
	require.NotRegexp(t, dmlStatementPattern, sql)
}
