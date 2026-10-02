---
description: Check the Bridge Town connection and summarize recent model activity
---

Check whether Bridge Town is connected and working.

1. Call the Bridge Town `list_models` tool.
2. If the call fails because the server is not authenticated, or the tool is not
   available, tell the user to run `/mcp`, select `bridge-town`, and choose
   **Authenticate** to sign in through the browser. Then stop.
3. If it succeeds, report the number of models and, for up to five of the most
   recently updated ones, call `list_runs` and summarize the latest run's status
   and time in one line each.

Keep the report under ten lines. Do not create files or start runs.
