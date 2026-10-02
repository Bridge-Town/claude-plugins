# Bridge Town plugin

Build, run, review, and share version-controlled Python financial models in
[Bridge Town](https://bridgetown.builders) from Claude Code or Codex.

Full guide: https://www.bridgetown.builders/docs/getting-started/claude-code-plugin/

## What's included

| Component | Description |
| --- | --- |
| MCP server | `bridge-town` at `https://api.bridgetown.builders/mcp`, OAuth sign-in in the browser. No API token. |
| Skills | `working-with-bridge-town` (operating guide) plus workflow skills for revenue, expense, headcount, cash flow, unit economics, usage-based pricing and marketplace GMV models; scenario analysis; native sheets; Google Sheets; Excel conversion; dashboards; data discovery; collaboration. |
| Agent | `model-reviewer`: runs both sides of a model branch or pull request, compares the runs, and reports findings. It never merges. |
| Command | `/bridge-town:status`: connection check and recent-run summary. |
| Hook | Asks for confirmation before deletes, rollbacks, merges, sharing changes, and Google Sheet publishing. |

## Install (Claude Code)

```text
/plugin marketplace add Bridge-Town/claude-plugins
/plugin install bridge-town@bridge-town
```

Then run `/mcp`, select `bridge-town`, choose **Authenticate**, and finish the
sign-in in your browser. Check the connection with `/bridge-town:status`.

If you already connected Bridge Town on Claude.ai with the same account,
Claude Code uses that connection; the skills, agent and hook apply to it.

## Install (Codex)

Add this repository as a marketplace source in Codex, install `bridge-town`, and
complete the OAuth sign-in on first use.

## Requirements

- A Bridge Town account: https://app.bridgetown.builders
- Network access to `https://api.bridgetown.builders`

## Support

support@bridgetown.builders · [Privacy](https://bridgetown.builders/privacy) ·
[Terms](https://bridgetown.builders/terms)
