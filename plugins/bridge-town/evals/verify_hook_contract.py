"""Manually verify the Bridge Town Claude Code confirmation hook contract."""

from __future__ import annotations

import json
import re
import shlex
from pathlib import Path
from typing import Any, cast

ROOT = Path(__file__).resolve().parents[3]
HOOKS_FILE = ROOT / "plugins/bridge-town/hooks/hooks.json"
CONTRACT_MANIFEST = ROOT / "mcp-directory/contract/v1/manifest.json"
PROTECTED_TOOLS = (
    "delete_model",
    "delete_branch",
    "delete_bsheet",
    "delete_bsheet_row_column",
    # Keep both destructive legacy aliases protected while the dated window
    # still translates them to the canonical handlers.
    "delete_native_sheet",
    "delete_native_sheet_row_column",
    "remove_data_source",
    "rollback_version",
    "merge_branch",
    "merge_pull_request",
    "close_pull_request",
    "manage_collaborator",
    # Retired into manage_collaborator(action="remove"); kept protected while
    # the dated window still translates the old name to the destructive action.
    "remove_model_collaborator",
    "manage_dashboard_share",
    "respond_to_model_share",
    # Retired into respond_to_model_share (action="accept" | "reject" |
    # "revoke"); kept protected while the dated window translates them.
    "withdraw_model_share",
    "publish_run_output_to_google_sheet",
    # Writes into an existing Google Sheet that Bridge Town cannot roll back.
    "append_google_sheet_rows",
    # Irreversible or overwriting actions the contract classes as destructive.
    "accept_model_share_request",
    "archive_commentary",
    "cancel_import",
    "cancel_run",
    "discard_staged_edit",
    "sync_shared_model",
    # Publishing or sharing actions the contract classes as additive or external.
    "create_export_download_link",
    "request_model_share",
    "manage_workspace_template",
    # create_dashboard(source="repo") publishes a dashboard package; the hook
    # matches by tool name, so both sources are protected.
    "create_dashboard",
    # Retired into create_dashboard(source="repo"); kept protected while
    # the dated window still translates it.
    "publish_repo_dashboard",
)
EXCLUDED_TOOLS = (
    # In-place edits to versioned or re-editable content: a later call can undo
    # them, so the hook does not ask before each one.
    "commit_files",
    "patch_file",
    "recalculate_bsheet",
    "update_bsheet_cells",
    "format_bsheet",
    "refresh_bsheet_output_view",
    "refresh_google_sheet_snapshot",
    "update_pull_request",
    "upsert_commentary",
)
PREFIXES = (
    "bridge-town",
    "plugin_bridge-town_bridge-town",
    "claude_ai_Bridge_Town",
)


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def load_hook_config() -> tuple[re.Pattern[str], str]:
    config = json.loads(HOOKS_FILE.read_text(encoding="utf-8"))
    entries = config.get("hooks", {}).get("PreToolUse", [])
    if len(entries) != 1:
        fail("expected one PreToolUse matcher")

    matcher = re.compile(entries[0]["matcher"])
    command_hooks = entries[0].get("hooks", [])
    if len(command_hooks) != 1 or command_hooks[0].get("type") != "command":
        fail("expected one command hook")
    command = command_hooks[0].get("command", "")
    return matcher, command


def check_matcher(matcher: re.Pattern[str]) -> None:
    for prefix in PREFIXES:
        for tool in PROTECTED_TOOLS:
            name = f"mcp__{prefix}__{tool}"
            if not matcher.fullmatch(name):
                fail(f"protected tool is not matched: {name}")
        for tool in EXCLUDED_TOOLS:
            name = f"mcp__{prefix}__{tool}"
            if matcher.fullmatch(name):
                fail(f"reversible tool unexpectedly requires confirmation: {name}")


def check_destructive_coverage() -> None:
    """Every tool the contract classes as destructive is protected or deliberately excluded."""
    if not CONTRACT_MANIFEST.exists():
        # The public plugin mirror ships without the contract; the source repo checks it.
        return
    manifest = json.loads(CONTRACT_MANIFEST.read_text(encoding="utf-8"))
    destructive = {
        tool["name"] for tool in manifest["tools"] if tool["safety_class"] == "destructive"
    }
    unlisted = sorted(destructive - set(PROTECTED_TOOLS) - set(EXCLUDED_TOOLS))
    if unlisted:
        fail(f"destructive tools are neither protected nor excluded: {unlisted}")
    registered = {tool["name"] for tool in manifest["tools"]}
    # Old names the server still translates until their expiry date (see
    # services/mcp_server/tool_name_compatibility.py). They are not in the
    # manifest but must stay protected until the translation expires.
    aliases = {
        "delete_native_sheet",
        "delete_native_sheet_row_column",
        "remove_model_collaborator",
        "accept_model_share_request",
        "withdraw_model_share",
        "publish_repo_dashboard",
    }
    stale = sorted((set(PROTECTED_TOOLS) | set(EXCLUDED_TOOLS)) - registered - aliases)
    if stale:
        fail(f"hook lists name tools that are not registered: {stale}")


def hook_response(command: str) -> dict[str, Any]:
    try:
        argv = shlex.split(command)
    except ValueError as exc:
        fail(f"configured handler command is invalid: {exc}")
    if len(argv) != 3 or argv[:2] != ["printf", "%s\\n"]:
        fail("configured handler is not the expected static printf command")
    try:
        response = json.loads(argv[2])
    except json.JSONDecodeError as exc:
        fail(f"configured handler does not contain valid response JSON: {exc}")
    if not isinstance(response, dict):
        fail("configured handler response is not a JSON object")
    return cast(dict[str, Any], response)


def check_response(response: dict[str, Any]) -> None:
    output = response.get("hookSpecificOutput", {})
    if not isinstance(output, dict):
        fail("handler response has an invalid hookSpecificOutput")
    if output.get("hookEventName") != "PreToolUse":
        fail("handler response has the wrong hook event")
    if output.get("permissionDecision") != "ask":
        fail("handler does not ask for confirmation")
    if "Bridge Town" not in output.get("permissionDecisionReason", ""):
        fail("handler response does not explain why confirmation is needed")


def main() -> None:
    matcher, command = load_hook_config()
    check_matcher(matcher)
    check_destructive_coverage()
    check_response(hook_response(command))
    protected = len(PROTECTED_TOOLS) * len(PREFIXES)
    excluded = len(EXCLUDED_TOOLS) * len(PREFIXES)
    print(
        f"PASS: {protected} protected tool prefixes match, {excluded} reversible calls stay "
        "outside the matcher, every destructive tool is covered, and the handler returns "
        "a PreToolUse ask."
    )


if __name__ == "__main__":
    main()
