"""Helpers for rendering router configuration output."""

from __future__ import annotations

from ..config import Config


def render_config_text(cfg: Config) -> str:
    """Render a concise config summary."""
    return (
        f"code_root: {cfg.codex.code_root}\n"
        f"sandbox: {cfg.codex.sandbox}\n"
        f"ask_for_approval: {cfg.codex.ask_for_approval}\n"
        f"network_access: {cfg.codex.network_access}\n"
        f"model: {cfg.codex.model}\n"
        f"model_reasoning_effort: {cfg.codex.model_reasoning_effort}\n"
        f"session_idle_ttl_seconds: {cfg.state.session_idle_ttl_seconds}\n"
        f"git_bootstrap_enabled: {cfg.git.enabled}\n"
        f"git_user_name_set: {bool((cfg.git.user_name or '').strip())}\n"
        f"git_user_email_set: {bool((cfg.git.user_email or '').strip())}\n"
        f"git_credential_helper_set: {bool((cfg.git.credential_helper or '').strip())}\n"
        f"prefix: {cfg.discord.prefix}\n"
        f"allow_plain_prompts: {cfg.discord.allow_plain_prompts}\n"
        f"require_private_channels: {cfg.discord.require_private_channels}\n"
        f"self_user_id_set: {bool((cfg.discord.self_user_id or '').strip())}\n"
        f"peer_user_id_set: {bool((cfg.discord.peer_user_id or '').strip())}\n"
        f"bot_message_delay_seconds: {cfg.discord.bot_message_delay_seconds}\n"
        f"bot_require_direct_mention: {cfg.discord.bot_require_direct_mention}\n"
        f"bot_require_keywords: {cfg.discord.bot_require_keywords}\n"
        f"bot_process_keywords: {len(cfg.discord.bot_process_keywords)}\n"
        f"bot_prepend_peer_mention: {cfg.discord.bot_prepend_peer_mention}\n"
        f"blocked_waiting_user_marker: {cfg.discord.blocked_waiting_user_marker}\n"
        f"channel regex: {cfg.discord.channel_name_regex}\n"
        f"allowed_user_ids: {len(cfg.discord.allowed_user_ids)}\n"
        f"allow_bot_author_ids: {len(cfg.discord.allow_bot_author_ids)}\n"
        f"dm_admin_enabled: {cfg.discord.dm_admin_enabled}\n"
        f"dm_admin_user_ids: {len(cfg.discord.dm_admin_user_ids)}\n"
        f"totp_enabled: {cfg.discord.totp_enabled}\n"
        f"totp_window: {cfg.discord.totp_window}\n"
        f"totp_max_failures: {cfg.discord.totp_max_failures}\n"
        f"totp_failure_window_seconds: {cfg.discord.totp_failure_window_seconds}\n"
        f"totp_cooldown_seconds: {cfg.discord.totp_cooldown_seconds}\n"
        f"totp_enforce_git: {cfg.discord.totp_enforce_git}\n"
        f"totp_enforce_gh: {cfg.discord.totp_enforce_gh}\n"
        f"totp_enforce_high_risk: {cfg.discord.totp_enforce_high_risk}\n"
        f"run_startup_progress_timeout_seconds: {cfg.runtime.run_startup_progress_timeout_seconds}\n"
        f"health_bind: {cfg.runtime.health_bind or '<disabled>'}\n"
        f"health_path: {cfg.runtime.health_path}"
    )
