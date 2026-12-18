<img width="1280" height="640" alt="f233812b-d47a-46d4-8d3e-0547fd1a3833" src="https://github.com/user-attachments/assets/256c4c54-e4ca-48ca-83a3-1b9471c2614c" />

﻿LiverpoolMethod
A prompt-and-file-driven, four-agent workflow that turns specifications into traceable test plans, executed tests and documented results.

# The Liverpool Method — v1.0.0 (VS Code edition)

Four AI agents that turn a specification (FDS) into a reviewed test plan, execute it, and document the results.

| | |
|---|---|
| **Ringo** | Conducts the process, routes execution, writes the report |
| **John** | Reads the spec → what is relevant for testing: requirements with full excerpts, open questions, exclusions list |
| **Paul** | Designs the tests from John's catalogue (never from the raw spec), then executes them (or guides you) |
| **George** | Independently audits the tests against the FDS, verifies every result |

Domain-agnostic: no training needed. You give context in one short file.

See `ABOUT.md` for what this is and why it is built this way, and `FILES.md` for a guide to every file in the pack.

## Install (2 minutes)
1. Copy into the target project root: `../AGENTS.md` (renamed to `AGENTS.md` at that root), this `liverpool/` folder and `../.github/agents/`.
2. `pip install openpyxl` (for the Excel helper).
3. Put your FDS in the project (or know its path).
4. Nothing else is needed up front. If a test needs an extra tool (browser, database, interface…), the agent will ask at that moment — see `guides/adding_tools.md`.

## Use
1. In Copilot Chat (Agent mode) choose the agent **Ringo**.
2. Say: *"Start a Liverpool campaign for docs/FDS_xxx.pdf"*.
3. Ringo asks first: spec, **document format** (default Excel, or describe it, or share a reference file), scope, context, environment.
4. Follow the gates: **Help!** (answer open questions and review what John excluded) → **Ticket To Ride** (plan reviewed) → **Let It Be** (you approve the plan). In Full campaigns, Ringo saves the plan deliverable and asks for explicit execution authorization before execution; the agents begin only after yes. Then **The End** (you review/sign the report).

Starting directly with John, Paul or George? They will explain that Ringo is needed to activate and coordinate a campaign, then ask if you still want to continue with that specialist on their own.

## Two modes
- **Full campaign:** read → design → review → approve and save the plan →
  authorize execution → execute → verify → report.
- **Plan-only:** if you have no system or environment to test against, Ringo proposes it: you get the approved plan, traceability and run sheets, and the report states that no tests were executed. You can switch to a full campaign later.

## What you get (`liverpool-work/`)
**Your deliverables are in `liverpool-work/deliverables/`:** the approved test plan, the executed test document with results, the report and the evidence. Everything else in `liverpool-work/` is working material.

The Excel workbook (Requirements, Open Questions, Exclusions, Test Cases, Findings, live Traceability), evidence files, hand-raise log and the final report. You can edit the workbook any time; agents re-read it before using it.

A diagram of the whole flow is in `guides/method_flow.mermaid` (renders in VS Code with a Mermaid extension, GitHub and most Markdown tools).

## Design in one paragraph
**Core** = the method (`liverpool/`, plain Markdown, tool-independent). **Adapter** = tool wiring only (`.github/agents/`, a few lines each). Other tools: copy the core and write a thin adapter, or just keep `AGENTS.md` and let the agent load `ringo.md`.

## License and versions
Licensed under the **Apache License 2.0** (see `LICENSE` and `NOTICE`): you may use, modify and redistribute it, including commercially, keeping the notices. The current version is in `VERSION`; changes are listed in `CHANGELOG.md`.

## Contact
Questions, feedback or bug reports: **integraitionai@gmail.com**

## Known limits
- Frontmatter fields/tool names for VS Code custom agents change over time; check the current VS Code docs if an agent doesn't appear or a tool name is rejected.
- Subagent isolation (George's independence) depends on your VS Code version. If unsure, open a new chat for George.
- If the deliverable is not the default workbook, it is generated from the workbook at "Let It Be" and results are filled in at "The End" (a manual sync risk is possible if you edit both).
- Agents cannot read some formats (scanned PDFs, exotic Word features); they will ask for a text copy.
- Check your company policy before sending a client FDS to any AI service.
