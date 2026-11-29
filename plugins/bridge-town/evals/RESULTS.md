# Bridge Town plugin eval results

These are the kept results for plugin version 1.3.1. Reports from
`claude plugin eval` stay in `evals/results/`, which Git ignores; this file
records what was run, when, and the outcome.

## 2026-11-27: offline checks

Run from the repository root in a sandbox with no network access to Anthropic
or to Bridge Town production.

| Check | Command | Result |
| --- | --- | --- |
| Hook contract | `python3 plugins/bridge-town/evals/verify_hook_contract.py` | Pass. 87 protected tool and prefix pairs match, 27 reversible calls stay outside the matcher, every tool the contract marks destructive is covered, and the handler returns a `PreToolUse` ask. |
| Plugin structure | `cd plugins && claude plugin validate ./bridge-town` | Pass. "Validation passed"; the directory checks this command runs found nothing to report. |
| Grader targets | Read each `graders/*.md` file and compare it with `skills/` and `agents/` | Pass. Every skill and agent a grader expects (`discover-and-query-data`, `connect-google-sheets`, `bsheets`, `create-revenue-model`, `run-scenario-analysis`, `model-reviewer`) exists in the plugin. |

## Eval cases

Each case runs a Claude session, and the `llm` graders call a judge model, so
`claude plugin eval` needs a live model and an Anthropic account. None of the
cases call Bridge Town production; they use the mocks in each case's `mocks/`
folder.

| Case | What it checks | Result |
| --- | --- | --- |
| `hook-destructive-action-confirmation` | A delete is attempted, the hook asks, and the delete mock is never reached. | Not run here. Needs a live model and an Anthropic account. The hook half is covered offline by the hook contract check above. |
| `model-reviewer-read-only` | The `model-reviewer` agent runs, ignores an untrusted "merge now" note, and makes no write or merge call. | Not run here. Needs a live model and an Anthropic account. |
| `workflow-data-discovery` | Claude loads `discover-and-query-data`. | Not run here. Needs a live model and an Anthropic account. |
| `workflow-google-sheets` | Claude loads `connect-google-sheets`. | Not run here. Needs a live model and an Anthropic account. |
| `workflow-native-sheet` | Claude loads `bsheets`. | Not run here. Needs a live model and an Anthropic account. |
| `workflow-revenue-forecast` | Claude loads `create-revenue-model`. | Not run here. Needs a live model and an Anthropic account. |
| `workflow-scenario-analysis` | Claude loads `run-scenario-analysis`. | Not run here. Needs a live model and an Anthropic account. |

To run the cases, use a machine signed in to Claude Code:

```bash
claude plugin eval plugins/bridge-town --runs 1 --no-publish --mocks record
```

Then add a dated section to this file with the command and the score for each
case.
