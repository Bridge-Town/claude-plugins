---
name: working-with-bridge-town
description: "Operating guide for the Bridge Town MCP tools. Use at the start of any Bridge Town task: building, editing, or running a financial model, reading run outputs or native sheets, working with branches and pull requests, or publishing dashboards and Google Sheets. Covers tool discovery, the sandbox contract, output display rules, and which actions need the user's confirmation."
---

# Working with Bridge Town

Bridge Town stores each financial model as a version-controlled repository of
Python files. You edit the files, run them in an isolated sandbox, and share the
results. All of this goes through the `bridge-town` MCP server that this plugin
connects.

## Finding the right tool

- 14 tools are always loaded and cover the daily path: `list_models`,
  `create_model`, `describe_model`, `list_files`, `read_file`, `patch_file`,
  `commit_files`, `run_model`, `list_runs`, `get_run`, `list_data_sources`,
  `query_data`, plus `search_tools` and `get_tool`.
- The other tools (branches, pull requests, native sheets, dashboards, sharing,
  Google Sheets, imports, exports, templates, versions) are deferred. Find them
  with `search_tools` (a plain-language query) and load a schema with `get_tool`
  before calling it. Do not guess argument names.
- Start an unfamiliar model with `describe_model`, then `list_files`. Read
  before you write.

## Editing models

- Prefer `patch_file` for small changes and `commit_files` for coordinated
  multi-file changes. Write a meaningful commit message: it becomes the model's
  history.
- For anything the user may want to compare or discard, such as a scenario or an
  experimental assumption change, work on a branch (`create_branch`) and
  compare it (`compare_branches`, `compare_runs`) before merging.

## The sandbox contract

`run_model` executes the model's `run.py` (or the file passed as `path`) in a
container with:

- no network access: never write code that fetches URLs or calls APIs;
- read-only model code at `/repo` and read-only data snapshots at `/data`.
  Prefer `from bridge_town.data import read_csv` over hard-coded `/data`
  paths, and read `/data/_sources.json` when two sources share a file name;
- writable `/outputs` and `/tmp`. Results must be written to `/outputs` to be
  captured;
- the standard library plus numpy, pandas and openpyxl, and a 5-minute limit.

If `get_run` reports `truncated=true`, fetch the full result with
`get_run_output` instead of re-running the model.

## Showing results

- When a tool returns an MCP App view (native sheets, output sheet views,
  dashboards), that view is the display. Check `run_state` and
  `model_freshness`, confirm in one sentence that the numbers are current (or
  say which run they come from), and stop. Do not rebuild the same numbers as
  an HTML page, artifact, chart, or markdown table.
- To show financial statements produced by a run, call
  `create_output_sheet_view`. Use `get_run_output` for raw data or stdout.
- Model-derived charts belong in a Bridge Town dashboard
  (`create_dashboard_from_run`), so they stay traceable to the run that
  produced them.

## Ask before these actions

These actions cannot be undone, or they publish, share, or change access. State
what will happen and get an explicit yes first, even if the user asked for the
outcome earlier in the conversation:

- deleting a model, branch, native sheet, sheet rows or columns, or data
  source;
- `rollback_version`, `merge_branch`, `merge_pull_request`,
  `close_pull_request`;
- adding, changing, or removing collaborators, dashboard shares, or model
  shares;
- `publish_run_output_to_google_sheet`.

The plugin's hook also asks the user to confirm these calls in Claude Code.

## Related skills

Workflow skills in this plugin cover the common jobs: revenue, expense,
headcount, cash flow, unit economics, usage-based pricing and marketplace GMV
models; scenario analysis; native sheets; Google Sheets; Excel conversion;
dashboards; data discovery; and collaboration.
