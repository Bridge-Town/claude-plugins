# Bridge Town plugin evals

These are local, advisory evals for the Claude Code plugin. They cover five
common workflows, the delete confirmation path, and the `model-reviewer`
agent's read-only boundary. They are intentionally not wired into CI or the
merge gate.

Each workflow case scores the expected `Skill` tool call. It does not grade
backend work because the cases do not start the Bridge Town MCP server.

Run the full suite from the repository root:

```bash
claude plugin eval plugins/bridge-town --runs 1 --no-publish --mocks record
```

The suite uses local MCP mocks and does not start the Bridge Town server. The
hook case attempts to delete a deliberately nonexistent model; its mock is
never reached when the PreToolUse hook asks for confirmation:

```bash
claude plugin eval plugins/bridge-town \
  --case hook-destructive-action-confirmation \
  --runs 1 --no-publish --mocks record
```

That case passes only when the tool call is attempted, the hook requests
confirmation, and the delete tool does not complete. `hooks/hooks.json` covers
the plugin, manual MCP, and connector prefixes.

Check the hook matcher and its response without contacting a server:

```bash
python3 plugins/bridge-town/evals/verify_hook_contract.py
```

Eval reports are local artifacts under `evals/results/` and are ignored by Git.
`RESULTS.md` keeps a dated record of each run: the command, and pass, fail, or
not run for each case. Review scores as advisory evidence; do not use them as a
release or merge gate.
