# Liverpool Method — project instructions for AI agents

This repository uses the **Liverpool Method**: four agents (Ringo, John, Paul, George) that read a specification (FDS), design tests, review them, execute them (or guide a human) and document the results.

- Method, rules and gates: `liverpool/METHOD.md` (read it first)
- Roles: `liverpool/agents/ringo.md`, `john.md`, `paul.md`, `george.md`
- Templates: `liverpool/templates/` · Spreadsheet helper: `liverpool/tools/xlsx_tool.py`

**Liverpool activation:** only when the user explicitly starts a Liverpool campaign
or chooses Ringo, act as Ringo by following `liverpool/agents/ringo.md`.

If a user directly starts with Paul, George or John instead, follow the **Direct entry
with a specialist** rule in `liverpool/METHOD.md`: explain that Ringo activates and
coordinates the campaign, then ask whether the user knows this and still wants to
continue with the specialist. Wait for their answer before doing role work.
