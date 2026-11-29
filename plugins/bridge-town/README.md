# Bridge Town plugin

Version-controlled FP&A, in your agent.

Build, run, review, and share version-controlled Python financial models in
[Bridge Town](https://www.bridgetown.builders/) from Claude chat, Cowork, Claude
Code, or Codex.

Full guide: https://www.bridgetown.builders/docs/getting-started/claude-code-plugin/

## What's included

| Component | Description |
| --- | --- |
| MCP server | `bridge-town` at `https://api.bridgetown.builders/mcp`, OAuth sign-in in the browser. No API token. |
| Skills | `working-with-bridge-town` (operating guide) plus workflow skills for revenue, expense, headcount, cash flow, unit economics, usage-based pricing and marketplace GMV models; scenario analysis; native sheets; Google Sheets; Excel conversion; dashboards; data discovery; collaboration. |
| Agent | `model-reviewer`: runs both sides of a scenario or a change for review, compares the runs, and reports findings. It never adopts a change. |
| Command | `/bridge-town:status`: connection check and recent-run summary. |
| Hook | In Claude Code, asks you to confirm before Bridge Town tools that delete, undo, cancel, merge, share, change access, publish, or send data out of Bridge Town. The full list is below. |

## What runs and where data goes

- **Bridge Town server.** Every tool call goes over HTTPS to
  `api.bridgetown.builders`, the only host the plugin contacts. A call sends the
  arguments Claude chooses for it, such as a model name, file contents, a SQL
  query or cell values, and returns model files, run results or data from your
  Bridge Town workspace. Your workspace roles and permissions apply to every
  call.
- **Model code.** Models run on Bridge Town's servers in isolated sandboxes with
  no network access. Bridge Town does not run language models; Claude is the
  only AI in the loop.
- **Sign-in.** OAuth sign-in happens in your browser. Your Claude client stores
  the resulting tokens; the plugin does not read or store them.
- **Google Sheets.** Here your data leaves Bridge Town for another company's
  service. If you connect a Google account in Bridge Town, the Bridge Town
  server reads the sheets you pick. When you ask Claude to publish a run
  output, append rows, or create a spreadsheet, the server writes your model
  data into a spreadsheet in your Google account. Google then holds that copy
  under your Google account's terms, and deleting the model in Bridge Town does
  not delete the sheet. The plugin itself never contacts Google; the Bridge
  Town server does.
- **Exports and dashboards.** An export download link lets anyone who has the
  link download the model archive until the link expires. A shared dashboard is
  visible to the signed-in people you share it with. Both stay on Bridge Town's
  servers until someone downloads or opens them.
- **Hook.** In Claude Code, a `PreToolUse` hook in `hooks/hooks.json` runs
  before the tools listed below. Its only command is a `printf` that prints a
  fixed request to confirm. It reads no files, makes no network calls, and
  does not change your permission settings. Where a Claude surface does not run
  plugin hooks, that surface's own tool-approval prompts still apply.
- **Skills, agent and command.** These are Markdown instructions for Claude.
  They contain no executable code.
- **Evals.** The `evals/` folder holds developer test cases. The plugin never
  runs them.

## Actions that ask you to confirm

The hook asks before these Bridge Town tools run, under all three connection
names (`bridge-town`, `plugin_bridge-town_bridge-town`, and
`claude_ai_Bridge_Town`):

| Kind | Tools |
| --- | --- |
| Delete or remove | `delete_model`, `delete_branch`, `delete_bsheet`, `delete_bsheet_row_column`, `remove_data_source` |
| Undo, discard, cancel, or archive | `rollback_version`, `discard_staged_edit`, `cancel_run`, `cancel_import`, `archive_commentary` |
| Merge or close | `merge_branch`, `merge_pull_request`, `close_pull_request` |
| Share or change access | `manage_collaborator`, `manage_dashboard_share`, `manage_workspace_template`, `request_model_share`, `respond_to_model_share`, `sync_shared_model` |
| Publish or send data out | `publish_run_output_to_google_sheet`, `append_google_sheet_rows`, `create_dashboard`, `create_export_download_link` |

The hook also matches six older tool names that the server still accepts and
maps to the tools above: `delete_native_sheet`,
`delete_native_sheet_row_column`, `remove_model_collaborator`,
`accept_model_share_request`, `withdraw_model_share`, and
`publish_repo_dashboard`.

The hook does not ask before `create_google_spreadsheet`, which only makes a
new file in your own Google Drive, or before file edits such as `commit_files`
and `patch_file`, which you can undo with a rollback. For those, your Claude client's normal tool-approval settings apply.

## Install

Once Bridge Town is listed in the Claude directory, add it from claude.ai to
use it in Claude chat and Cowork, and sign in when Claude first uses a Bridge
Town tool.

In Claude Code:

```text
/plugin marketplace add Bridge-Town/claude-plugins
/plugin install bridge-town@bridge-town
```

Then run `/mcp`, select `bridge-town`, choose **Authenticate**, and finish the
sign-in in your browser. Check the connection with `/bridge-town:status`.

If you already connected Bridge Town on claude.ai with the same account,
Claude Code uses that connection; the skills, agent and hook apply to it.

## Install (Codex)

Add this repository as a marketplace source in Codex and install `bridge-town`.
On first tool use, Codex opens a browser sign-in (OAuth 2.1 with PKCE through
Bridge Town's identity provider) and stores the tokens locally. To test against
a staging or local server, change `mcpServers.bridge-town.url` in `.mcp.json`
to your non-production MCP endpoint.

## Requirements

- A Bridge Town account: https://app.bridgetown.builders
- Network access to `https://api.bridgetown.builders`

## Support

support@bridgetown.builders · [Privacy](https://www.bridgetown.builders/privacy) ·
[Terms](https://www.bridgetown.builders/terms) ·
[Security](https://www.bridgetown.builders/security)
