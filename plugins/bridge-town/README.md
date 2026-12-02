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
- **Permissions.** The plugin does not change your permission settings.
- **Skills, agent and command.** These are Markdown instructions for Claude.
  They contain no executable code.
- **Evals.** The `evals/` folder holds developer test cases. The plugin never
  runs them.

## Approvals and previews

Every tool that changes data is annotated as a write, so Claude can ask you before running it, depending on your approval settings. Deletes, merges, rollbacks and Google Sheets publishing also require a preview step on the server before anything changes.

The plugin does not change your permission settings.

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
Claude Code uses that connection; the skills and agent apply to it.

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
