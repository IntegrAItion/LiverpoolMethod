# Adding tools when an agent asks for one

Agents try first with what they have (workspace files, terminal, scripts). Most file-, data- and command-based tests need nothing extra. When an agent raises a hand because a test needs something more, this page helps you decide.

## Kinds of need → typical solution

| The test needs to… | Typical solution (pick what fits your case) |
|---|---|
| Read, compare, parse files in the workspace | Nothing — already possible |
| Run a program, batch job or script | Terminal access (already there in most setups); the agent can write helper scripts |
| Check a web or desktop UI | A browser-automation or UI-automation tool, e.g. a Playwright-based MCP server for web UIs; or you perform it (Guided) |
| Query a database | A database client in the terminal, or an MCP server for that database, with a **read-only** test account |
| Call an interface / API / message | HTTP access from the terminal, or a tool that can reach the test endpoint |
| Inspect logs or an external system | Export the logs to the workspace, or give controlled access to them |
| Touch hardware or a physical device | Usually you (Guided), or a test harness your team already has |

These are *examples*. Any MCP server or tool that solves the need works; the agents don't depend on a specific one.

## Adding an MCP server in VS Code (general shape)
1. Find the server's setup instructions (its own documentation).
2. Register it in your VS Code MCP configuration (a project file such as `.vscode/mcp.json`, or user settings). The exact syntax changes between versions: check the current VS Code MCP documentation.
3. Start it, make sure its tools are enabled in the chat tool list.
4. Tell the agent it's there. It will note it in `00_capabilities.md` and continue where it stopped.

Example shape (web UI testing; adapt to the tool you chose):
```json
{
  "servers": {
    "playwright": { "command": "npx", "args": ["@playwright/mcp@latest"] }
  }
}
```

## Safety
- An MCP server is third-party code running on your machine, and it may be able to read, write or call things on your behalf. Only add servers you trust and that your company policy allows.
- Prefer test environments and **read-only** accounts. Don't give production credentials.
- Never paste passwords in the chat: log in yourself in the tool's window, or use your normal secret handling.
- Agents never install or add tools on their own; they ask.
