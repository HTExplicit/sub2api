"""Reviewed source-to-test ownership; lists contain exact files, never prefixes."""

SOURCE_TEST_FILES = {}


def group(directory: str, sources: str, tests: str) -> None:
    for source in sources.split():
        path = directory + source + ".go"
        selected = SOURCE_TEST_FILES.setdefault(path, [])
        for test in tests.split():
            target = directory + test + "_test.go"
            if target not in selected:
                selected.append(target)


SERVICE = "backend/internal/service/"
# These names were reviewed for v0.2.20; new shared files do not inherit a rule.
for source in """
admin_user_email_blacklist anthropic_messages_url antigravity_gateway_compat
bedrock_stream billing_notification_worker custom_admin_key_accounts
custom_admin_key_statistics custom_admin_keys digest_session_store
mcp_oauth_service openai_codex_model_metadata openai_codex_models_service
openai_compact_body_signal openai_compat_prompt_cache_key
openai_cyber_session_block openai_gateway_anthropic_native_pump
openai_gateway_grok_model_input openai_gateway_grok_sse_filter
openai_gateway_grok_tool_protocol openai_gateway_messages_anthropic_native
openai_gateway_responses_chat_fallback openai_image_size_routing
openai_referral_service openai_responses_instructions_echo
openai_responses_orphan_precheck openai_ws_http_bridge
registration_email_blacklist session_memory_cache sse_transport_limits
""".split():
    group(SERVICE, source, source)

group(SERVICE, "account_test_service",
      "anthropic_messages_url account_test_service_openai_image account_test_service_antigravity")
group(SERVICE, "account_usage_service",
      "account_usage_service_setup_token_weekly antigravity_quota_groups custom_admin_key_statistics")
group(SERVICE, "admin_service", "admin_user_email_blacklist")
group(SERVICE, """
antigravity_gateway_compat_stream antigravity_gateway_streaming
antigravity_gateway_upstream gateway_forward_as_chat_completions
gateway_forward_as_responses gateway_forward_compat_stream
gateway_upstream_response openai_gateway_cc_pipeline
openai_gateway_chat_completions_anthropic_native
openai_gateway_responses_anthropic_native
""", "sse_transport_limits")
group(SERVICE, "antigravity_gateway_gemini", "antigravity_gemini_response_schema")
group(SERVICE, "antigravity_gateway_retry antigravity_internal500_penalty", "antigravity_internal500_scope")
group(SERVICE, "antigravity_gateway_service", "account_test_service_antigravity")
group(SERVICE, "antigravity_quota_fetcher", "antigravity_quota_groups antigravity_quota_fetcher")
group(SERVICE, "api_key_auth_cache api_key_auth_cache_impl", "billing_cache_service_rpm openai_privacy_gate_ctx")
group(SERVICE, "api_key_service", "api_key_service_cache")
group(SERVICE, "auth_email_oauth_auto", "auth_email_oauth_blacklist")
group(SERVICE, "auth_service", "auth_registration_email_blacklist mcp_oauth_service")
group(SERVICE, "balance_notify_service", "billing_notification_worker balance_notify_check")
group(SERVICE, "billing_cache_service", "billing_cache_service_rpm")
group(SERVICE, "billing_service pricing_service", "openai_images26 openai_images_model")
group(SERVICE, "custom_admin_key_openai_options group_capacity_service", "custom_admin_key_permissions")
group(SERVICE, "domain_constants setting_service", "registration_email_blacklist")
group(SERVICE, "gateway_anthropic_passthrough", "anthropic_messages_url sse_transport_limits")
group(SERVICE, "gateway_claude_oauth_body", "gateway_cache_control_paths")
group(SERVICE, "gateway_request", "gateway_request_reuse gateway_request_scalar_memory gateway_thinking_filter_precheck")
group(SERVICE, "gateway_upstream_request", "anthropic_messages_url")
group(SERVICE, "gateway_usage_billing", "gateway_usage_quota_worker billing_notification_worker")
group(SERVICE, "gemini_chat_completions_compat_service", "gemini_compat_thinking gemini_sse_line_limit")
group(SERVICE, "gemini_messages_compat_service", "gemini_messages_compat_service gemini_native_response_signal gemini_text_delta")
group(SERVICE, "grok_quota_service openai_quota_service", "custom_admin_key_statistics")
group(SERVICE, "openai_account_scheduler openai_gateway_scheduling", "openai_image_size_routing openai_privacy_gate_ctx")
group(SERVICE, "openai_apikey_responses_probe", "openai_apikey_responses_probe")
group(SERVICE, "openai_cyber_transcript", "openai_cyber_session_block")
group(SERVICE, "openai_gateway_chat_completions openai_gateway_messages",
      "sse_transport_limits openai_gpt61_terra openai_gateway_buffered_reasoning_content")
group(SERVICE, "openai_gateway_chat_completions_raw openai_gateway_messages_chat_fallback", "openai_gpt61_terra")
group(SERVICE, "openai_gateway_forward", "openai_request_patches openai_responses_instructions_echo")
group(SERVICE, "openai_gateway_grok", "grok_sse_transport_config openai_gateway_grok")
group(SERVICE, "openai_gateway_passthrough openai_gateway_response_handling",
      "sse_transport_limits openai_responses_instructions_echo openai_oauth_passthrough_non_stream")
group(SERVICE, "openai_gateway_request_body", "openai_request_patches openai_passthrough_normalization openai_gpt61_terra")
group(SERVICE, "openai_gateway_service openai_messages_continuation", "session_memory_cache")
group(SERVICE, "openai_gateway_usage", "openai_subscription_long_context")
group(SERVICE, "openai_image_dimensions", "openai_images26")
group(SERVICE, "openai_images", "openai_images26 openai_images_stream_limit_error openai_images_model")
group(SERVICE, "openai_images_direct", "openai_images_direct openai_images_direct_payload")
group(SERVICE, "openai_images_responses", "openai_images26 openai_images_stream_limit_error")
group(SERVICE, "openai_messages_digest_session", "session_memory_cache digest_session_store")
group(SERVICE, "openai_sse_data", "openai_sse_concatenated_json")
group(SERVICE, "openai_upstream_transport_error", "openai_upstream_transport_error_handle")
group(SERVICE, "openai_ws_v2/passthrough_relay", "openai_ws_v2/passthrough_relay")
group(SERVICE, "ratelimit_cn_providers", "ratelimit_cn_concurrency_403")
group(SERVICE, "ratelimit_service", "ratelimit_weekly_usage ratelimit_service_cn_quota_403")
group(SERVICE, "setting_public settings_view", "setting_service_public")
group(SERVICE, "user", "billing_cache_service_rpm")

INTERNAL = "backend/internal/"
group(INTERNAL, """
handler/admin/account_handler handler/admin/custom_admin_key_openai
handler/admin/custom_admin_key_statistics handler/admin/openai_oauth_handler
handler/admin/openai_referral_handler
""", "handler/admin/custom_admin_key_statistics")
group(INTERNAL, "handler/admin/custom_admin_key_accounts",
      "handler/admin/custom_admin_key_accounts handler/admin/custom_admin_key_permissions")
group(INTERNAL, "handler/admin/custom_admin_key_group_models", "handler/admin/custom_admin_key_permissions")
group(INTERNAL, "handler/admin/custom_admin_key_proxies", "handler/admin/custom_admin_key_proxies")
group(INTERNAL, "handler/admin/custom_admin_key_users handler/admin/user_handler", "handler/admin/custom_admin_key_users")
group(INTERNAL, "handler/admin/custom_admin_keys", "handler/admin/custom_admin_keys server/routes/custom_admin_key_full_access")
group(INTERNAL, "handler/admin/idempotency_helper", "handler/admin/custom_admin_key_idempotency_scope")
group(INTERNAL, "handler/admin/scoped_admin_content_response", "handler/admin/scoped_admin_content_response")
group(INTERNAL, "handler/admin/scoped_admin_subscription_response", "handler/admin/scoped_admin_subscription_response")
group(INTERNAL, "handler/admin/scoped_admin_usage_response", "handler/admin/scoped_admin_usage_response")
group(INTERNAL, "handler/admin/setting_handler_email_blacklist handler/admin/user_handler_email_blacklist",
      "handler/admin/email_blacklist_handler")
group(INTERNAL, "handler/admin/setting_handler_update", "handler/admin/setting_handler_stepup_switch")
group(INTERNAL, "handler/admin/audit_log_handler", "server/middleware/step_up")
group(INTERNAL, """
handler/gateway_handler handler/gateway_handler_chat_completions handler/gateway_handler_responses
handler/gateway_systemone handler/gemini_v1beta_handler handler/grok_media
handler/openai_alpha_search handler/openai_chat_completions handler/openai_embeddings
""", "handler/request_body_read_log handler/usage_record_async_boundary")
group(INTERNAL, "handler/gateway_handler handler/gateway_handler_chat_completions handler/gateway_handler_responses",
      "handler/usage_record_context_reuse")
group(INTERNAL, "handler/grok_audio", "handler/grok_audio_body handler/usage_record_async_boundary")
group(INTERNAL, "handler/gemini_cached_contents_handler handler/openai_gateway_count_tokens", "handler/request_body_read_log")
group(INTERNAL, "handler/image_task_handler", "handler/image_task_handler")
group(INTERNAL, "handler/mcp_oauth_handler", "handler/mcp_oauth_handler")
group(INTERNAL, "handler/openai_gateway_handler",
      "handler/openai_request_body_memory handler/openai_body_limit_passthrough_rule handler/openai_gateway_cyber handler/openai_automation_bootstrap")
group(INTERNAL, "handler/openai_images", "handler/openai_images_size_routing handler/usage_record_async_boundary")
group(INTERNAL, "handler/ops_error_logger", "handler/ops_error_logger")
group(INTERNAL, "handler/request_body_limit", "handler/request_body_limit")
group(INTERNAL, "handler/request_body_read_log", "handler/request_body_read_log")
group(INTERNAL, "handler/setting_handler", "handler/setting_handler_public")

group(INTERNAL, "repository/account_repo", "repository/custom_admin_key_scope")
group(INTERNAL, "repository/api_key_repo", "repository/api_key_repo_profit_projection_integration")
group(INTERNAL, "repository/custom_admin_key_group_capacity repository/custom_admin_key_group_models repository/custom_admin_key_scope",
      "repository/custom_admin_key_permissions")
group(INTERNAL, "repository/custom_admin_keys", "repository/custom_admin_keys repository/custom_admin_keys_postgres")
group(INTERNAL, "repository/gateway_cache", "repository/gateway_cache_cyber")
group(INTERNAL, "repository/http_upstream", "repository/http_upstream_drain")
group(INTERNAL, "repository/mcp_oauth", "repository/mcp_oauth repository/mcp_oauth_integration")
group(INTERNAL, "repository/scheduler_cache", "repository/scheduler_cache_unit")
group(INTERNAL, "repository/user_repo", "repository/mcp_oauth_integration repository/user_repo_last_used_unit")
group(INTERNAL, "repository/user_repo_email_blacklist", "repository/user_repo_email_blacklist_integration")
group(INTERNAL, "server/http", "server/request_body_read_timeout")
group(INTERNAL, "server/middleware/admin_auth", "server/middleware/custom_admin_keys")
group(INTERNAL, "server/middleware/api_key_auth", "server/middleware/api_key_auth")
group(INTERNAL, "server/middleware/api_key_auth_google", "server/middleware/api_key_auth_google")
group(INTERNAL, "server/middleware/audit_log", "server/middleware/audit_log")
group(INTERNAL, "server/middleware/cors", "server/middleware/cors")
group(INTERNAL, "server/middleware/group_model_allowlist", "server/middleware/request_body_memory")
group(INTERNAL, "server/middleware/panel_rate_limit", "server/middleware/custom_admin_key_rate_limit")
group(INTERNAL, "server/middleware/request_body_limit server/middleware/request_body_memory server/middleware/request_body_read_failure",
      "server/middleware/request_body_memory")
group(INTERNAL, "server/middleware/step_up", "server/middleware/step_up")
group(INTERNAL, "server/router server/routes/mcp", "server/routes/mcp server/routes/mcp_oauth")
group(INTERNAL, "server/routes/mcp", "server/routes/mcp_rate_limit")
group(INTERNAL, "server/routes/user", "server/routes/mcp_oauth")
group(INTERNAL, "server/routes/admin", "handler/admin/email_blacklist_handler")
group(INTERNAL, "server/routes/gateway", "server/middleware/request_body_memory server/request_body_read_timeout")

group("backend/cmd/server/", "wire wire_gen", "wire_gen")
group(INTERNAL, "config/config", "config/config config/mcp_config config/openai_transport_error_cooldown")
group(INTERNAL, "managementmcp/auth managementmcp/server", "managementmcp/server")
group(INTERNAL, "managementmcp/catalog", "managementmcp/catalog")
group(INTERNAL, "middleware/rate_limiter", "middleware/rate_limiter")
group(INTERNAL, "pkg/adminaccess/catalog pkg/adminaccess/policy",
      "pkg/adminaccess/catalog_permissions pkg/adminaccess/catalog_statistics pkg/adminaccess/full_access")
group(INTERNAL, "pkg/antigravity/gemini_types", "pkg/antigravity/tool_result_images")
group(INTERNAL, "pkg/antigravity/quota_summary", "pkg/antigravity/quota_summary")
group(INTERNAL, "pkg/antigravity/request_transformer", "pkg/antigravity/request_transformer pkg/antigravity/attribution pkg/antigravity/tool_result_images")
group(INTERNAL, "pkg/antigravity/stream_transformer", "pkg/antigravity/stream_response_shape")
group(INTERNAL, "pkg/gemini/function_response", "pkg/gemini/function_response")
group(INTERNAL, "pkg/googleapi/status", "pkg/googleapi/status")
group(INTERNAL, "pkg/openai/constants", "pkg/openai/constants")
for source in "body body_budget body_read_error read_timeout upstream_drain write_timeout".split():
    group(INTERNAL, "pkg/httputil/" + source, "pkg/httputil/" + source)

# Fixture and benchmark changes are tied to their direct behavior tests.
SOURCE_TEST_FILES.update({
    "backend/internal/handler/admin/admin_service_stub_test.go": [INTERNAL + "handler/admin/email_blacklist_handler_test.go"],
    "backend/internal/repository/fixtures_integration_test.go": [INTERNAL + "repository/mcp_oauth_integration_test.go"],
    "backend/internal/service/gateway_service_benchmark_test.go": [SERVICE + "gateway_request_reuse_test.go"],
    "backend/internal/service/openai_request_patches_benchmark_test.go": [SERVICE + "openai_request_patches_test.go"],
    "backend/internal/service/openai_responses_orphan_precheck_benchmark_test.go": [SERVICE + "openai_responses_orphan_precheck_test.go"],
    "backend/internal/web/embed_on.go": [INTERNAL + "web/embed_test.go"],
    "backend/internal/pkg/openai/codex_gpt61_terra.json": [INTERNAL + "pkg/openai/constants_test.go", SERVICE + "openai_gpt61_terra_test.go"],
    "backend/migrations/249_mcp_oauth.sql": [INTERNAL + "repository/mcp_oauth_integration_test.go"],
    "backend/resources/model-pricing/model_prices_and_context_window.json": [SERVICE + "openai_images26_test.go"],
    "deploy/config.example.yaml": [INTERNAL + "config/mcp_config_test.go", INTERNAL + "config/openai_transport_error_cooldown_test.go"],
})

# These inputs only assemble already tested types/providers or version metadata.
COMPILE_ONLY_FILES = {
    "backend/cmd/server/VERSION",
    "backend/internal/handler/dto/settings.go",
    "backend/internal/handler/handler.go",
    "backend/internal/handler/wire.go",
    "backend/internal/repository/wire.go",
    "backend/internal/service/audit_log.go",
    "backend/internal/service/wire.go",
}

APICOMPAT = INTERNAL + "pkg/apicompat/"
group(APICOMPAT, "anthropic_to_responses anthropic_to_responses_response responses_to_anthropic",
      "responses_anthropic_cache_creation")
group(APICOMPAT, "chatcompletions_anthropic_bridge", "anthropic_cache_creation_usage")
group(APICOMPAT, "chatcompletions_responses_bridge",
      "anthropic_cache_creation_usage chatcompletions_responses_bridge_agent_message")
group(APICOMPAT, "types", "anthropic_cache_creation_usage anthropic_cache_read_usage")
group(SERVICE, "openai_gateway_ollama_cloud_cc_reasoning openai_json_object_field_edit",
      "openai_json_object_field_edit")
SOURCE_TEST_FILES.update({
    INTERNAL + "pkg/openai/codex_gpt62_astra.json": [SERVICE + "openai_gpt62_test.go"],
    INTERNAL + "pkg/openai/codex_gpt62_sol.json": [SERVICE + "openai_gpt62_test.go"],
    "backend/migrations/252_channel_pricing_ultrafast_multiplier.sql": [
        INTERNAL + "repository/channel_ultrafast_pricing_integration_test.go",
    ],
})

# Official v0.2.21 and reviewed retirement callers; exact files only.
SOURCE_TEST_FILES.update({
    'backend/internal/domain/constants.go': ['backend/internal/domain/constants_test.go'],
    'backend/internal/handler/admin/channel_handler.go': ['backend/internal/handler/admin/channel_handler_test.go'],
    'backend/internal/handler/admin/setting_handler.go': ['backend/internal/handler/admin/setting_handler_partial_payload_test.go'],
    'backend/internal/handler/admin/setting_handler_audit.go': ['backend/internal/handler/admin/setting_handler_partial_payload_test.go'],
    'backend/internal/handler/available_channel_handler.go': ['backend/internal/handler/available_channel_handler_test.go'],
    'backend/internal/handler/composite_platform.go': ['backend/internal/handler/composite_platform_test.go'],
    'backend/internal/handler/model_plaza_handler.go': ['backend/internal/handler/model_plaza_handler_test.go'],
    'backend/internal/handler/no_account_error.go': ['backend/internal/handler/no_account_error_test.go'],
    'backend/internal/handler/openai_page_context.go': ['backend/internal/handler/openai_page_context_test.go'],
    'backend/internal/handler/stream_error_event.go': ['backend/internal/handler/stream_error_event_test.go'],
    'backend/internal/payment/provider/easypay.go': ['backend/internal/payment/provider/easypay_refund_test.go'],
    'backend/internal/pkg/claude/constants.go': ['backend/internal/pkg/claude/models_52_test.go'],
    'backend/internal/pkg/claude/effort_catalog.go': ['backend/internal/pkg/claude/effort_catalog_test.go'],
    'backend/internal/pkg/sysutil/memory.go': ['backend/internal/pkg/sysutil/memory_test.go'],
    'backend/internal/repository/channel_repo_account_stats_pricing.go': ['backend/internal/repository/channel_repo_pricing_time_test.go'],
    'backend/internal/repository/channel_repo_pricing.go': ['backend/internal/repository/channel_repo_pricing_reasoning_test.go', 'backend/internal/repository/channel_repo_pricing_time_test.go'],
    'backend/internal/repository/migrations_runner.go': ['backend/internal/repository/migrations_runner_api_key_cost_index_test.go'],
    'backend/internal/repository/openai_oauth_service.go': ['backend/internal/repository/openai_oauth_service_test.go'],
    'backend/internal/repository/refresh_token_cache.go': ['backend/internal/repository/refresh_token_cache_test.go'],
    'backend/internal/repository/req_client_pool.go': ['backend/internal/repository/req_client_pool_test.go'],
    'backend/internal/repository/usage_log_repo_insert.go': ['backend/internal/repository/usage_log_repo_insert_shape_unit_test.go'],
    'backend/internal/repository/usage_log_repo_query.go': ['backend/internal/repository/usage_log_repo_request_type_test.go'],
    'backend/internal/securityaudit/prompt_enqueue.go': ['backend/internal/securityaudit/prompt_worker_wake_test.go'],
    'backend/internal/securityaudit/prompt_service.go': ['backend/internal/securityaudit/prompt_service_test.go'],
    'backend/internal/securityaudit/prompt_worker.go': ['backend/internal/securityaudit/prompt_worker_test.go'],
    'backend/internal/service/account_scheduling_threshold_eval.go': ['backend/internal/service/account_scheduling_threshold_eval_test.go'],
    'backend/internal/service/account_stats_pricing.go': ['backend/internal/service/account_stats_pricing_test.go'],
    'backend/internal/service/account_test_reasoning.go': ['backend/internal/service/account_test_reasoning_test.go'],
    'backend/internal/service/apicompat_config.go': ['backend/internal/service/openai_reasoning_effort_policy_test.go'],
    'backend/internal/service/billing_context_schedule.go': ['backend/internal/service/billing_context_schedule_test.go'],
    'backend/internal/service/billing_token_cost_request.go': ['backend/internal/service/billing_token_cost_request_test.go'],
    'backend/internal/service/channel.go': ['backend/internal/service/channel_test.go'],
    'backend/internal/service/channel_available.go': ['backend/internal/service/channel_available_test.go'],
    'backend/internal/service/channel_service.go': ['backend/internal/service/channel_service_test.go'],
    'backend/internal/service/gateway_forward.go': ['backend/internal/service/gateway_forward_partial_usage_test.go'],
    'backend/internal/service/gateway_model_availability.go': ['backend/internal/service/gateway_model_availability_test.go'],
    'backend/internal/service/gateway_scheduling.go': ['backend/internal/service/gateway_scheduling_slot_release_test.go'],
    'backend/internal/service/gateway_service.go': ['backend/internal/service/gateway_service_selection_failure_stats_test.go'],
    'backend/internal/service/model_plaza_service.go': ['backend/internal/service/model_plaza_service_test.go'],
    'backend/internal/service/model_pricing_resolver.go': ['backend/internal/service/model_pricing_resolver_test.go'],
    'backend/internal/service/model_rate_limit.go': ['backend/internal/service/model_rate_limit_test.go'],
    'backend/internal/service/openai_account_model_transient.go': ['backend/internal/service/openai_account_model_transient_test.go'],
    'backend/internal/service/openai_account_runtime_block_fastpath.go': ['backend/internal/service/openai_account_runtime_block_fastpath_test.go'],
    'backend/internal/service/openai_alpha_search.go': ['backend/internal/service/openai_alpha_search_test.go'],
    'backend/internal/service/openai_bulk_account_settings.go': ['backend/internal/service/admin_service_bulk_update_test.go'],
    'backend/internal/service/openai_codex_account_identity.go': ['backend/internal/service/openai_codex_account_identity_test.go'],
    'backend/internal/service/openai_codex_fingerprint.go': ['backend/internal/service/openai_codex_fingerprint_test.go'],
    'backend/internal/service/openai_codex_identity.go': ['backend/internal/service/openai_codex_identity_test.go'],
    'backend/internal/service/openai_codex_transform.go': ['backend/internal/service/openai_codex_transform_test.go'],
    'backend/internal/service/openai_codex_version_sync_service.go': ['backend/internal/service/openai_codex_version_sync_service_test.go'],
    'backend/internal/service/openai_compact_probe.go': ['backend/internal/service/openai_compact_probe_test.go'],
    'backend/internal/service/openai_compact_sse_keepalive.go': ['backend/internal/service/openai_compact_sse_keepalive_test.go'],
    'backend/internal/service/openai_compact_stream_bridge.go': ['backend/internal/service/openai_compact_stream_bridge_test.go'],
    'backend/internal/service/openai_compat_model.go': ['backend/internal/service/openai_compat_model_test.go'],
    'backend/internal/service/openai_content_session_seed.go': ['backend/internal/service/openai_content_session_seed_test.go'],
    'backend/internal/service/openai_embeddings.go': ['backend/internal/service/openai_embeddings_test.go'],
    'backend/internal/service/openai_gateway_count_tokens.go': ['backend/internal/service/openai_gateway_count_tokens_test.go'],
    'backend/internal/service/openai_gateway_grok_chat_bridge.go': ['backend/internal/service/openai_gateway_grok_chat_bridge_test.go'],
    'backend/internal/service/openai_gateway_model_availability.go': ['backend/internal/service/gateway_model_availability_test.go'],
    'backend/internal/service/openai_gateway_upstream_errors.go': ['backend/internal/service/openai_upstream_transport_error_handle_test.go'],
    'backend/internal/service/openai_images_balance.go': ['backend/internal/service/openai_images_balance_test.go'],
    'backend/internal/service/openai_images_json_keepalive.go': ['backend/internal/service/openai_images_json_keepalive_test.go'],
    'backend/internal/service/openai_live.go': ['backend/internal/service/openai_live_test.go'],
    'backend/internal/service/openai_model_alias.go': ['backend/internal/service/openai_model_alias_test.go'],
    'backend/internal/service/openai_model_mapping.go': ['backend/internal/service/openai_model_mapping_test.go'],
    'backend/internal/service/openai_oauth_service.go': ['backend/internal/service/openai_oauth_service_auth_url_test.go', 'backend/internal/service/openai_oauth_service_refresh_test.go'],
    'backend/internal/service/openai_plugin_transport.go': ['backend/internal/service/plugin_manager_routing_test.go'],
    'backend/internal/service/openai_previous_response_id.go': ['backend/internal/service/openai_previous_response_id_test.go'],
    'backend/internal/service/openai_privacy_service.go': ['backend/internal/service/openai_privacy_cf_challenge_test.go', 'backend/internal/service/openai_privacy_retry_test.go'],
    'backend/internal/service/openai_proxy_stream_circuit.go': ['backend/internal/service/openai_proxy_stream_circuit_test.go'],
    'backend/internal/service/openai_quota_auto_reset.go': ['backend/internal/service/openai_quota_auto_reset_test.go'],
    'backend/internal/service/openai_raw_stream_truncation.go': ['backend/internal/service/openai_gateway_chat_completions_raw_test.go'],
    'backend/internal/service/openai_reasoning_effort_policy.go': ['backend/internal/service/openai_reasoning_effort_policy_test.go'],
    'backend/internal/service/openai_responses_ingress_compat.go': ['backend/internal/service/openai_responses_ingress_compat_test.go'],
    'backend/internal/service/openai_responses_input_compat.go': ['backend/internal/service/openai_responses_input_compat_test.go'],
    'backend/internal/service/openai_responses_namespace.go': ['backend/internal/service/openai_responses_namespace_test.go'],
    'backend/internal/service/openai_routing_hint.go': ['backend/internal/service/openai_routing_hint_test.go'],
    'backend/internal/service/openai_sticky_compat.go': ['backend/internal/service/openai_sticky_compat_test.go'],
    'backend/internal/service/openai_team_linked_error.go': ['backend/internal/service/ratelimit_service_openai_team_linked_test.go'],
    'backend/internal/service/openai_ws_client.go': ['backend/internal/service/openai_ws_client_test.go'],
    'backend/internal/service/openai_ws_forwarder.go': ['backend/internal/service/openai_ws_forwarder_test.go'],
    'backend/internal/service/openai_ws_forwarder_ingress.go': ['backend/internal/service/openai_ws_forwarder_ingress_test.go'],
    'backend/internal/service/openai_ws_forwarder_logutil.go': ['backend/internal/service/openai_ws_forwarder_logutil_test.go'],
    'backend/internal/service/openai_ws_forwarder_payload.go': ['backend/internal/service/openai_ws_forwarder_retry_payload_test.go'],
    'backend/internal/service/openai_ws_forwarder_support.go': ['backend/internal/service/openai_ws_forwarder_test.go'],
    'backend/internal/service/openai_ws_forwarder_v2.go': ['backend/internal/service/openai_ws_forwarder_v2_test.go'],
    'backend/internal/service/openai_ws_pool.go': ['backend/internal/service/openai_ws_pool_test.go'],
    'backend/internal/service/openai_ws_search_activation.go': ['backend/internal/service/openai_ws_search_activation_test.go'],
    'backend/internal/service/openai_ws_state_store.go': ['backend/internal/service/openai_ws_state_store_test.go'],
    'backend/internal/service/openai_ws_v2_passthrough_adapter.go': ['backend/internal/service/openai_ws_v2_passthrough_lifecycle_test.go', 'backend/internal/service/openai_ws_v2_passthrough_adapter_effort_test.go'],
    'backend/internal/service/ops_upstream_context.go': ['backend/internal/service/ops_upstream_context_test.go'],
    'backend/internal/service/payment_config_service.go': ['backend/internal/service/payment_config_service_test.go'],
    'backend/internal/service/pelican_account_generator.go': ['backend/internal/service/pelican_account_generator_test.go'],
    'backend/internal/service/pelican_test_catalog.go': ['backend/internal/service/pelican_test_catalog_test.go'],
    'backend/internal/service/refresh_token_cache.go': ['backend/internal/service/auth_service_refresh_race_test.go'],
    'backend/internal/service/setting_gateway_runtime.go': ['backend/internal/service/setting_service_codex_policy_test.go', 'backend/internal/service/setting_claude_code_version_test.go'],
    'backend/internal/service/setting_parse.go': ['backend/internal/service/setting_service_update_test.go'],
    'backend/internal/service/setting_update.go': ['backend/internal/service/setting_service_update_test.go'],
    'backend/internal/service/system_prompt_openai.go': ['backend/internal/service/system_prompt_test.go'],
    'backend/internal/service/upstream_models.go': ['backend/internal/service/upstream_models_test.go'],
    'backend/internal/service/usage_log.go': ['backend/internal/service/usage_log_test.go'],
    'backend/migrations/249_add_usage_logs_api_key_cost_index_notx.sql': ['backend/migrations/usage_log_api_key_cost_index_test.go'],
    'backend/migrations/250_openai_cache_write_ttl.sql': ['backend/internal/repository/openai_cache_write_ttl_integration_test.go'],
})

COMPILE_ONLY_FILES.update({
    'backend/cmd/server/main.go',
    'backend/ent/migrate/schema.go',
    'backend/ent/mutation.go',
    'backend/ent/runtime/runtime.go',
    'backend/ent/schema/usage_log.go',
    'backend/ent/usagelog.go',
    'backend/ent/usagelog/usagelog.go',
    'backend/ent/usagelog/where.go',
    'backend/ent/usagelog_create.go',
    'backend/ent/usagelog_update.go',
    'backend/internal/handler/dto/mappers.go',
    'backend/internal/handler/dto/types.go',
})

SOURCE_TEST_FILES.update({
    "backend/internal/service/account.go": [SERVICE + "admin_account_taxonomy_test.go"],
    "backend/internal/service/account_test_stream.go": [SERVICE + "account_test_stream_contract_test.go"],
    "backend/internal/service/ops_service.go": [SERVICE + "ops_service_redaction_test.go"],
})

SOURCE_TEST_FILES.update({
    "backend/internal/repository/temp_unsched_cache.go": [INTERNAL + "repository/temp_unsched_cache_health_test.go"],
    "backend/internal/service/account_test_model.go": [SERVICE + "account_test_models_test.go"],
    "backend/internal/service/admin_account.go": [SERVICE + "admin_account_taxonomy_test.go", SERVICE + "admin_service_bulk_update_test.go"],
    "backend/internal/service/cn_provider_balance_check_service.go": [SERVICE + "cn_provider_balance_check_service_test.go"],
    "backend/internal/service/grok_credential_failure.go": [SERVICE + "grok_credential_failure_test.go"],
    "backend/internal/service/oauth_service.go": [SERVICE + "oauth_service_test.go"],
    "backend/internal/service/temp_unsched.go": [SERVICE + "temp_unsched_scope_test.go"],
    "backend/internal/service/token_refresh_service.go": [SERVICE + "token_refresh_service_test.go", SERVICE + "token_refresh_pool_health_test.go"],
})

SOURCE_TEST_FILES.update({
    "backend/internal/handler/admin/account_today_stats_cache.go": [INTERNAL + "handler/admin/custom_admin_key_statistics_test.go"],
    "backend/internal/handler/admin/snapshot_cache.go": [INTERNAL + "handler/admin/snapshot_cache_test.go"],
    "backend/internal/service/group_model_allowlist.go": [SERVICE + "group_model_allowlist_test.go"],
    "backend/internal/testutil/stubs.go": [INTERNAL + "handler/grok_media_slots_test.go"],
})

SOURCE_TEST_FILES.update({
    "backend/internal/pkg/httpclient/pool.go": [INTERNAL + "pkg/httpclient/pool_test.go"],
    "backend/internal/pkg/openai_compat/upstream_capability.go": [INTERNAL + "pkg/openai_compat/upstream_capability_test.go"],
    "backend/internal/pkg/tlsfingerprint/dialer.go": [INTERNAL + "pkg/tlsfingerprint/dialer_test.go"],
})

# Prompt insertion owns the actual HTTP/WS retry seam, not only binding storage.
SOURCE_TEST_FILES.update({
    "backend/internal/service/system_prompt_inject.go": [SERVICE + "system_prompt_responses_retry_test.go", SERVICE + "system_prompt_responses_retry_ws_test.go"],
    "backend/internal/service/system_prompt_openai.go": [SERVICE + "system_prompt_responses_retry_test.go", SERVICE + "system_prompt_responses_retry_ws_test.go"],
})

SOURCE_TEST_FILES.update({
    "backend/internal/service/audit_log_service.go": [SERVICE + "audit_log_test.go"],
    "backend/internal/service/openai_cyber_policy.go": [SERVICE + "openai_cyber_policy_test.go"],
    "backend/internal/service/ops_concurrency.go": [SERVICE + "account_load_factor_test.go", SERVICE + "ops_metrics_collector_projection_test.go"],
    "backend/internal/service/ops_metrics_collector.go": [SERVICE + "ops_metrics_collector_projection_test.go"],
})

# Official v0.2.22 inputs: exact protocol, pricing, scheduler and storage seams.
group(SERVICE, "account_test_model account_test_service", "account_test_claude_model")
group(SERVICE, """
openai_gateway_forward openai_gateway_passthrough
openai_gateway_chat_completions openai_gateway_messages
""", "openai_shadow_autoreset_observation")
group(SERVICE, "admin_group group", "admin_service_group")
group(SERVICE, "admin_group_duplicate", "admin_group_duplicate")
group(SERVICE, "antigravity_compat_committed_no_content", "antigravity_compat_committed_no_content")
group(SERVICE, "antigravity_gemini_thinking_variant", "antigravity_gemini_thinking_variant")
group(SERVICE, "batch_image_provider_vertex", "batch_image_provider_vertex")
group(SERVICE, "bedrock_request gateway_bedrock", "bedrock_request gateway_service_bedrock_beta")
group(SERVICE, "channel_monitor_quota_fetcher", "channel_monitor_quota_fetcher")
group(SERVICE, "chat_completions_metadata", "chat_completions_metadata")
group(SERVICE, "cn_provider_quota_service", "cn_providers")
group(SERVICE, "composite_platform", "composite_platform")
group(SERVICE, "custom_group_usage_rollup", "custom_group_usage_rollup")
group(SERVICE, "dashboard_aggregation_service", "custom_group_usage_rollup")
group(SERVICE, "error_passthrough_runtime grok_media", "grok_media_errors grok_upstream_errors")
group(SERVICE, "gateway_billing_header", "gateway_billing_header gateway_request_json_equivalence")
group(SERVICE, "gateway_count_tokens", "gateway_count_tokens_raw_headers")
group(SERVICE, "gateway_tool_rewrite", "gateway_tool_rewrite gateway_request_json_equivalence")
group(SERVICE, "gateway_websearch_emulation", "gateway_websearch_emulation gateway_request_json_equivalence")
group(SERVICE, "gemini_cached_content", "gemini_cached_content")
group(SERVICE, "gemini_compat_response_format", "gemini_compat_response_format")
group(SERVICE, "gemini_compat_thinking", "gemini_compat_thinking")
group(SERVICE, "gemini_models_endpoints", "gemini_models_endpoints")
group(SERVICE, "gemini_quota", "gemini_quota")
group(SERVICE, "gemini_session", "gemini_session")
group(SERVICE, "gemini_tool_call_boundary", "gemini_parallel_tools")
group(SERVICE, "grok_search_count", "grok_search_count")
group(SERVICE, "grok_upstream_errors", "grok_upstream_errors grok_upstream_error_fields")
group(SERVICE, "json_escape_probe", "json_escape_probe")
group(SERVICE, "openai_call_output_probe", "hot_path_zero_copy")
group(SERVICE, "openai_first_output_timeout", "openai_first_output_timeout")
group(SERVICE, "openai_models_list", "openai_models_list")
group(SERVICE, "openai_responses_tool_schema", "openai_responses_tool_schema")
group(SERVICE, "opencode_go", "opencode_go")
group(SERVICE, "ratelimit_bedrock", "ratelimit_bedrock")
group(SERVICE, "scheduler_snapshot_service",
      "scheduler_snapshot_batch_query scheduler_snapshot_fallback_coalesce scheduler_snapshot_transient_expiry")
group(SERVICE, "usage_billing_lane", "usage_billing_lane")
group(SERVICE, "vertex_locations", "vertex_locations")
group(SERVICE, "vertex_service_account", "vertex_service_account")

group(INTERNAL, "handler/admin/group_handler", "handler/admin/group_handler_openai_fast")
group(INTERNAL, "handler/gateway_helper", "handler/gateway_helper_ping handler/gateway_helper_hotpath")
group(INTERNAL, "handler/user_msg_queue_helper", "handler/user_msg_queue_helper_ping")
group(INTERNAL, "handler/usage_handler", "handler/usage_handler_daily handler/usage_handler_sort")
group(INTERNAL, "payment/provider/alipay", "payment/provider/alipay")
group(INTERNAL, "pkg/antigravity/claude_types", "service/antigravity_gemini_thinking_variant")
group(INTERNAL, "pkg/antigravity/schema_cleaner", "pkg/antigravity/schema_cleaner")
group(INTERNAL, "pkg/gemini/models pkg/geminicli/models", "service/gemini_models_endpoints")
group(INTERNAL, "pkg/usagestats/usage_log_types", "repository/usage_log_repo_request_type")
group(INTERNAL, "web/html_cache_headers", "web/html_cache_headers")

group(INTERNAL, "repository/custom_group_usage_rollup_repo",
      "repository/dashboard_aggregation_group_usage repository/group_usage_rollup_nonblocking_integration")
group(INTERNAL, "repository/dashboard_aggregation_repo", "repository/dashboard_aggregation_group_usage")
group(INTERNAL, "repository/group_repo", "repository/api_key_repo_openai_fast_projection_integration")
group(INTERNAL, "repository/http_upstream_keepalive repository/http_upstream_keepalive_linux",
      "repository/http_upstream_keepalive_linux")
group(INTERNAL, "repository/usage_billing_batch_repo", "repository/usage_billing_batch_repo_integration")
group(INTERNAL, "repository/usage_billing_repo",
      "repository/usage_billing_repo_unit repository/usage_billing_batch_repo_integration")
group(INTERNAL, "repository/usage_cleanup_repo", "repository/usage_cleanup_repo")
group(INTERNAL, "repository/usage_log_repo_stats repository/usage_log_repo_trend", "repository/usage_log_repo_request_type")
group(INTERNAL, "repository/user_group_rate_repo", "repository/user_group_rate_repo_sync")

# Benchmark fixtures exercise the equivalence contracts, not the benchmarks.
SOURCE_TEST_FILES.update({
    SERVICE + "gateway_request_json_bench_test.go": [SERVICE + "gateway_request_json_equivalence_test.go"],
    SERVICE + "gateway_request_json_legacy_test.go": [SERVICE + "gateway_request_json_equivalence_test.go"],
    INTERNAL + "repository/integration_harness_test.go": [INTERNAL + "repository/group_usage_rollup_nonblocking_integration_test.go"],
    "backend/migrations/251_group_force_openai_ultrafast.sql": ["backend/migrations/group_force_openai_ultrafast_migration_test.go"],
    "backend/migrations/251_group_usage_rollup_nonblocking_build.sql": [
        "backend/migrations/group_usage_rollup_migration_test.go",
        INTERNAL + "repository/group_usage_rollup_nonblocking_integration_test.go",
    ],
})

# These additions are generated fields or interfaces, with runtime behavior
# covered by the explicit group administration and scheduler contracts above.
COMPILE_ONLY_FILES.update({
    "backend/ent/group.go",
    "backend/ent/group/group.go",
    "backend/ent/group/where.go",
    "backend/ent/group_create.go",
    "backend/ent/group_update.go",
    "backend/ent/schema/group.go",
    SERVICE + "account_service.go",
    SERVICE + "scheduler_cache.go",
    SERVICE + "usage_billing.go",
    # !linux only declares the empty Control hook; the Linux socket test does
    # not execute this platform branch. Retain compilation ownership explicitly.
    INTERNAL + "repository/http_upstream_keepalive_other.go",
})

# Official v0.2.24 inputs use their directly affected regression cases.
group(INTERNAL, "pkg/claude/sampling", "pkg/claude/sampling")
group(INTERNAL, "pkg/websearch/exa", "pkg/websearch/exa")
group(INTERNAL, "pkg/websearch/manager pkg/websearch/provider pkg/websearch/types",
      "pkg/websearch/manager")
group(INTERNAL, "repository/ops_repo_openai_token_stats",
      "repository/ops_repo_openai_token_stats_integration")
group(INTERNAL, "securityaudit/coordinator securityaudit/prompt_scanner securityaudit/prompt_snapshot",
      "securityaudit/prompt_memory_optimization")
group(INTERNAL, "server/middleware/ingress_reject server/middleware/request_field_conflict",
      "server/middleware/request_field_conflict")
group(INTERNAL, "service/anthropic_models_list", "handler/gateway_models")
group(SERVICE, "account_test_service_typesafe", "account_test_service_typesafe")
group(SERVICE, "admin_user user_platform_quota_defaults", "admin_service_create_user")
group(SERVICE, "antigravity_bare429_scope", "antigravity_bare429_request_scope")
group(SERVICE, "antigravity_gateway_claude", "antigravity_bare429_after_loop")
group(SERVICE, "gateway_systemone", "gateway_systemone")
group(SERVICE, "image_generation_intent", "image_generation_intent_prefilter")
group(SERVICE, "oauth_refresh_api", "oauth_refresh_api")
group(SERVICE, "openai_codex_tool_names", "openai_codex_tool_names")
group(SERVICE, "openai_gateway_buffered_hosted_items", "openai_gateway_buffered_hosted_items")
group(SERVICE, "openai_gateway_deepseek_anthropic_thinking", "openai_gateway_deepseek_anthropic_thinking")
group(SERVICE, "websearch_config", "websearch_config_exa")

SOURCE_TEST_FILES.update({
    SERVICE + "gateway_request_scan_benchmark_test.go": [SERVICE + "gateway_request_scan_equivalence_test.go"],
    SERVICE + "image_generation_intent_prefilter_benchmark_test.go": [SERVICE + "image_generation_intent_prefilter_test.go"],
    SERVICE + "openai_responses_namespace_benchmark_test.go": [SERVICE + "openai_responses_namespace_equivalence_test.go"],
    SERVICE + "openai_responses_tool_schema_benchmark_test.go": [SERVICE + "openai_responses_tool_schema_scan_test.go"],
})
for seed in ("19981bffc2abbaf1", "430233b3de39cf96", "6c31f0fa5746a2cd", "e90985907f88433e"):
    SOURCE_TEST_FILES[SERVICE + "testdata/fuzz/FuzzOpenAIResponsesToolSchemaGatesAreNecessary/" + seed] = [
        SERVICE + "openai_responses_tool_schema_scan_test.go",
    ]

# Official v0.2.26 inputs use the existing tests for their changed behavior.
group(INTERNAL, "handler/admin/account_upstream_billing_probe",
      "handler/admin/account_upstream_billing_probe")
group(INTERNAL, "handler/gateway_key_billing", "handler/gateway_key_billing server/routes/gateway_key_billing")
group(INTERNAL, "handler/openai_images_safety", "handler/openai_images_safety")
group(INTERNAL, "repository/content_moderation_repo", "repository/content_moderation_repo")
group(SERVICE, "account_header_override account_header_override_vars", "account_header_override_vars")
group(SERVICE, "account_test_service_cn_adaptive", "account_test_service_cn_adaptive")
group(SERVICE, "admin_proxy proxy", "admin_service_proxy_quality admin_proxy_partial_update")
group(SERVICE, "cline_usage", "cline")
group(SERVICE, "cn_provider_balance_service", "cn_provider_balance_service")
group(SERVICE, "command_code_usage", "command_code_usage")
group(SERVICE, "content_moderation", "content_moderation_queue_lazy")
group(SERVICE, "content_moderation_image_safety", "content_moderation_image_safety")
group(SERVICE, "content_moderation_input", "content_moderation_input")
group(SERVICE, "crs_sync_service", "crs_sync_helpers")
group(SERVICE, "gateway_tool_rewrite_stream", "gateway_tool_rewrite_stream")
group(SERVICE, "gateway_upstream_transport_error", "gateway_upstream_transport_error")
group(SERVICE, "gemini_sse_comment_compat", "gemini_sse_comment_compat")
group(SERVICE, "gemini_upstream_transport_error", "gemini_upstream_transport_error")
group(SERVICE, "grok_audio", "grok_audio")
group(SERVICE, "grok_observed_models", "grok_observed_models_log")
group(SERVICE, "model_protocol_catalog", "model_protocol_catalog")
group(SERVICE, "openai_gateway_gemini_thought_signature", "openai_gateway_gemini_thought_signature")
group(SERVICE, "openai_opencode_session", "openai_opencode_session")
group(SERVICE, "seedance", "seedance")
group(SERVICE, "upstream_billing_probe", "upstream_billing_probe admin_account_upstream_billing_probe")

OPENAI = INTERNAL + "pkg/openai/"
SOURCE_TEST_FILES[OPENAI + "codex_gpt61_sol.json"] = [OPENAI + "constants_test.go"]
for model in ("gpt5_1", "gpt5_2", "gpt5_5", "gpt5_6", "gpt6_astra", "gpt6_luna", "gpt6_sol"):
    SOURCE_TEST_FILES[f"{OPENAI}instructions_{model}.txt"] = [OPENAI + "instructions_test.go"]

# Official v0.2.27 inputs use their behavior-specific regression tests.
group(INTERNAL, "domain/codex_models_manifest_config service/group_codex_models_manifest",
      "handler/dto/group_mapper_codex_manifest service/admin_service_group")
group(INTERNAL, "handler/admin/content_moderation_handler",
      "handler/admin/content_moderation_accounts_handler handler/admin/content_moderation_engine")
group(INTERNAL, "handler/admin/setting_handler_runtime", "handler/admin/setting_handler_websearch_emulation")
group(INTERNAL, "handler/batch_image_handler", "handler/image_task_handler")
group(INTERNAL, "handler/content_moderation_account_gate handler/content_moderation_helper",
      "handler/content_moderation_account_gate")
group(INTERNAL, "handler/gateway_web_search", "handler/content_moderation_account_gate")
group(INTERNAL, "handler/openai_live", "handler/openai_live")
group(INTERNAL, "handler/security_audit_errors handler/security_audit_helper",
      "handler/security_audit_errors handler/security_audit_helper")
group(INTERNAL, "pkg/typesafe/client", "pkg/typesafe/client")
group(INTERNAL, "pkg/websearch/tavily", "pkg/websearch/tavily")
group(INTERNAL, "repository/content_moderation_accounts", "repository/content_moderation_accounts_unit")
group(INTERNAL, "securityaudit/coordinator_legacy securityaudit/prompt_types", "securityaudit/coordinator")
group(SERVICE, "batch_image_public", "batch_image_public")
group(SERVICE, "content_moderation_accounts", "content_moderation_accounts")
group(SERVICE, "content_moderation_engines content_moderation_typesafe", "content_moderation_engines")
group(SERVICE, "content_moderation_fastpath", "content_moderation_runtime_cache content_moderation_queue_lazy")
group(SERVICE, "openai_codex_models_etag", "openai_codex_models_etag openai_codex_models_etag_ws")
group(SERVICE, "openai_codex_models_pinned", "openai_codex_models_pinned")
group(SERVICE, "openai_gateway_chat_session_id", "openai_gateway_chat_session_id")
group(SERVICE, "openai_quota_manual_reset", "openai_quota_manual_reset")
group(SERVICE, "openai_upstream_connection_reset", "openai_upstream_connection_reset_retry")
group(SERVICE, "openai_ws_http_bridge_history", "openai_ws_http_bridge_history")
group(SERVICE, "openai_ws_string_input", "openai_ws_string_input")
group(SERVICE, "retry_after", "retry_after")

# Official v0.2.28 migration and feature coverage.
COMPILE_ONLY_FILES.update({
    "backend/ent/channelmonitor/channelmonitor.go",
    "backend/ent/channelmonitorrequesttemplate/channelmonitorrequesttemplate.go",
    "backend/ent/schema/channel_monitor.go",
    "backend/ent/schema/channel_monitor_request_template.go",
})
SOURCE_TEST_FILES.update({
    "backend/migrations/243_ollama_cloud_channel_monitor_provider.sql": [
        "backend/migrations/ollama_cloud_platform_migration_test.go",
    ],
    "frontend/src/constants/platformCatalog.builtin.json": [SERVICE + "platform_catalog_test.go"],
})
group(INTERNAL, "domain/platforms", "domain/platforms service/platform_catalog")
group(INTERNAL, "handler/admin/channel_monitor_handler handler/admin/channel_monitor_template_handler",
      "handler/admin/channel_monitor_duplicate service/channel_monitor_ollama_cloud")
group(INTERNAL, "handler/composite_pool_attempt_policy", "handler/composite_pool_attempt_policy")
group(INTERNAL, "handler/endpoint", "handler/endpoint handler/endpoint_upstream_record")
group(INTERNAL, "handler/failover_loop", "handler/failover_loop")
group(INTERNAL, "handler/gateway_inflight_reservation", "handler/gateway_inflight_reservation")
group(INTERNAL, "model/error_passthrough_rule", "model/error_passthrough_rule")
group(INTERNAL, "pkg/antigravity/response_transformer", "pkg/antigravity/response_transformer")
group(INTERNAL, "pkg/ctxkey/ctxkey", "server/routes/gateway_composite_cross_platform_dispatch")
group(INTERNAL, "repository/account_repo_ollama_cloud_usage", "repository/account_repo_ollama_cloud_usage")
group(INTERNAL, "repository/http_upstream_gzip_request", "repository/http_upstream_gzip_request")
group(INTERNAL, "repository/proxy_repo", "repository/proxy_repo_search")
group(INTERNAL, "securityaudit/prompt_inline_data", "securityaudit/prompt_inline_data")
group(SERVICE, "account_ollama_cloud_pricing_gate", "account_ollama_cloud_pricing_gate")
group(SERVICE, "anthropic_apikey_auth", "anthropic_apikey_auth_ollama")
group(SERVICE, "antigravity_oauth_service", "antigravity_oauth_service")
group(SERVICE, "billing_inflight_reservation", "billing_inflight_reservation")
group(SERVICE, "channel_monitor_checker channel_monitor_const channel_monitor_template_types channel_monitor_validate",
      "channel_monitor_ollama_cloud")
group(SERVICE, "chat_completions_cache_control", "chat_completions_cache_control")
group(SERVICE, "composite_account_claims", "composite_account_claims")
group(SERVICE, "composite_generic_pool", "composite_generic_pool_scheduling")
group(SERVICE, "composite_model_route composite_route_resolver", "composite_route_resolver")
group(SERVICE, "composite_pool_policy", "composite_pool_attempt_policy")
group(SERVICE, "gateway_request_pricing", "gateway_request_pricing")
group(SERVICE, "gemini_grounding gemini_responses_compat_service gemini_responses_state", "gemini_5md_fixes")
group(SERVICE, "model_availability_diagnosis_cache", "model_availability_diagnosis_cache")
group(SERVICE, "ollama_cloud_messages_max_tokens", "ollama_cloud_messages_max_tokens")
group(SERVICE, "ollama_cloud_models", "ollama_cloud_models")
group(SERVICE, "ollama_cloud_usage", "ollama_cloud_usage")
group(SERVICE, "openai_account_scheduler_unit", "openai_account_scheduler")
group(SERVICE, "openai_canonical_seed_json", "openai_canonical_seed_json")
group(SERVICE, "openai_codex_models_fallback", "openai_codex_models_fallback")
group(SERVICE, "openai_codex_request_compression", "openai_codex_request_compression")
group(SERVICE, "openai_gateway_ollama_cloud_max_tokens", "openai_gateway_ollama_cloud_max_tokens")
group(SERVICE, "openai_gateway_ollama_cloud_pricing_preflight",
      "openai_gateway_ollama_cloud_pricing_preflight gateway_ollama_cloud_pricing_preflight")
group(SERVICE, "openai_responses_item_id", "openai_responses_item_id")
group(SERVICE, "openai_responses_rejected_field_retry", "openai_responses_rejected_field_retry")
group(SERVICE, "openai_silent_refusal", "openai_gateway_chat_completions_raw openai_gateway_service")
group(SERVICE, "openai_tool_continuation", "openai_tool_continuation")
group(SERVICE, "openai_upstream_client_error", "openai_upstream_client_error")
group(SERVICE, "openai_ws_message_limit", "openai_ws_message_limit")
group(SERVICE, "payment_fulfillment", "payment_fulfillment_order_not_found")
group(SERVICE, "payment_order_lifecycle payment_service", "payment_order_lifecycle")
group(SERVICE, "platform_catalog", "platform_catalog")
group(SERVICE, "provider_profile", "provider_profile")

# Official v0.2.29 and v0.2.30. Vite consumes the HTML entry and public manifest.
COMPILE_ONLY_FILES.update({"frontend/index.html", "frontend/public/manifest.webmanifest"})
SOURCE_TEST_FILES[OPENAI + "codex_gpt63_astra.json"] = [
    OPENAI + "instructions_test.go", SERVICE + "openai_gpt63_test.go",
]
group(INTERNAL, "handler/gateway_nonstream_drain",
      "handler/gateway_nonstream_drain handler/gateway_nonstream_drain_messages")
group(INTERNAL, "handler/openai_video_files", "server/routes/gateway_video_read")
for source in ("errors", "files", "remote", "turn"):
    group(INTERNAL + "pkg/openaivideo/", source, source)
for source in ("codex_video_read_bridge", "nonstream_client_disconnect", "openai_compact_fallback",
               "service_tier_billing", "upstream_response_model"):
    group(SERVICE, source, source)
group(SERVICE, "cline", "upstream_models")
group(SERVICE, "openai_quota_auto_reset_config", "openai_quota_auto_reset")
group(SERVICE, "ratelimit_cn_zhipu_quota_reset", "ratelimit_cn_quota_reset_429")

# Official v0.2.31. Restrict ownership to these sources and their direct tests.
for source in """
handler/admin/system_handler handler/gateway_claude_safeguard handler/gemini_interactions_handler
pkg/anthropicfp/dateline pkg/antigravity/client pkg/sysutil/binary_verify pkg/sysutil/executable
pkg/sysutil/restart pkg/timezone/timezone pkg/typesafe/systemone pkg/websearch/searchapi
repository/image_task_store server/drain/drain server/routes/common web/static_cache
service/account_systemone service/channel_model_listing service/codex_video_read_apikey_relay
service/gemini_image_generation_gate service/gemini_image_output_accounting service/gemini_interactions_service
service/image_billing_size service/image_task service/openai_endpoint_url
service/openai_gateway_cc_tool_call_identity service/openai_token_provider service/update_service
""".split():
    group(INTERNAL, source, source)
group(INTERNAL, "handler/sticky_session_guard", "handler/gateway_sticky_rollback")
group(INTERNAL, "handler/subscription_handler service/subscription_service", "handler/subscription_progress")
group(INTERNAL, "pkg/sysutil/boot_id", "server/routes/common")
group(INTERNAL, "pkg/sysutil/restart_other pkg/sysutil/restart_unix", "pkg/sysutil/restart")
group(INTERNAL, "server/drain/export_test", "server/drain/drain")
group(INTERNAL + "server/graceful/", "graceful_other listener_unix protocol supervisor_unix worker_unix",
      "graceful_unix")
group(INTERNAL, "setup/handler", "setup/setup")
group(SERVICE, "channel_monitor_runner", "channel_monitor_runner_lock")
group(SERVICE, "claude_safeguard", "claude_safeguard_audit")
group(SERVICE, "content_moderation_openai_safety content_moderation_redact", "content_moderation")
group(SERVICE, "gateway_messages_cache json_span_edit", "gateway_request_span_edit")
group(SERVICE, "gemini_oauth_service oauth_retry_wait", "oauth_retry_cancel")
group(SERVICE, "identity_service", "identity_service_user_agent_validation identity_service_version_floor")
group(SERVICE, "image_billing_multiplier", "gateway_image_token_rate")
group(SERVICE, "media_price_config", "billing_service_image")
group(SERVICE, "openai_sse_json_documents", "openai_sse_empty_data")
group(SERVICE, "openai_ws_large_request_benchmark_test", "openai_ws_large_request_fastpath")
group(SERVICE, "ops_user_error", "ops_user_error_cyber")
group(SERVICE, "scheduled_test_runner_service", "scheduled_test_runner_lock")
group(SERVICE, "systemone_platform", "account_systemone gateway_systemone")
SOURCE_TEST_FILES["backend/migrations/253_group_image_price_8k.sql"] = [
    "backend/migrations/group_image_price_8k_test.go",
]

# The usage handler exercises lower-bound pagination through the response envelope.
group(INTERNAL, "handler/admin/usage_handler pkg/pagination/pagination pkg/response/response",
      "handler/admin/usage_handler_request_type")
group(SERVICE, "error_passthrough_service", "error_passthrough_service")

# Official v0.2.33. Only these reviewed sources select their sibling tests.
for source in """
handler/alpha_search_limiter pkg/antigravity/oauth service/chat_input_audio
service/claude_code_validator service/claude_reset_credits service/gateway_websearch_block_filter
service/gemini_native_signature_cleaner service/image_output_accounting
service/openai_account_bound_history service/openai_encrypted_content_lineage
service/openai_gateway_grok_cache service/openai_gateway_grok_compact service/openai_request_filtered
service/payment_refund service/payment_resume_lookup
""".split():
    group(INTERNAL, source, source)
group(INTERNAL, "handler/auth_handler", "handler/auth_forgot_password")
group(INTERNAL, "handler/payment_handler", "handler/payment_handler_resume")
group(INTERNAL, "repository/channel_monitor_v2_aggregation", "repository/channel_monitor_v2_repo")
group(SERVICE, "channel_monitor_v2_error_taxonomy", "channel_monitor_v2")
group(SERVICE, "gemini_native_grounding", "gemini_native_grounding_billing")
group(SERVICE, "openai_stream_read_error", "openai_stream_read_failover")
group(SERVICE, "payment_amounts", "payment_fulfillment payment_order_lifecycle")
SOURCE_TEST_FILES[SERVICE + "testdata/background_state_system_prompt.txt"] = [
    SERVICE + "claude_code_validator_test.go",
]
SOURCE_TEST_FILES["backend/migrations/254_allow_8k_image_usage.sql"] = [
    INTERNAL + "repository/migrations_schema_integration_test.go",
]
