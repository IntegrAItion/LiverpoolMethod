# File guide

What every file in the Liverpool Method pack is, who uses it, and whether you need to touch it.

**Legend:** 👤 you may edit or fill it in · 🤖 read by the agents · 📄 documentation · ⚙️ tool

## Workspace integration

These files stay outside `liverpool/` because VS Code and coding agents discover them at workspace level.

| File | Type | What it is |
|---|---|---|
| `../AGENTS.md` | 🤖 | Workspace instructions for AI tools. Liverpool is available but activates only when requested. |
| `../.github/agents/` | 🤖 | VS Code custom-agent adapters for Ringo, John, Paul and George. |

## `liverpool/` — Liverpool package

| File | Type | What it is |
|---|---|---|
| `README.md` | 📄 | Install and use instructions. Start here. |
| `ABOUT.md` | 📄 | What the Liverpool Method is and what makes it different. |
| `FILES.md` | 📄 | This guide. |
| `LICENSE` | 📄 | Apache License 2.0: what everyone may do with the pack. |
| `NOTICE` | 📄 | Copyright holder, contact and name notice. Must be kept when redistributing. |
| `VERSION` | 📄 | The pack version (for example `1.0.0`). Ringo records it in each campaign's status and report. |
| `CHANGELOG.md` | 📄 | What changed in each version. |

## `.github/agents/` — VS Code adapters
Tool configuration only (name, description, allowed tools, handoff buttons). Each file points to the real instructions in `liverpool/agents/`. Copy this folder into your project so the four agents appear in Copilot Chat.

| File | Type | What it is |
|---|---|---|
| `ringo.agent.md` | 🤖 | Ringo, the entry point. Can call John, Paul and George as subagents and has handoff buttons to John and Paul. |
| `john.agent.md` | 🤖 | John, the reader. |
| `paul.agent.md` | 🤖 | Paul, the designer and executor. Lists no tools on purpose, so every tool you enable is available to him. |
| `george.agent.md` | 🤖 | George, the independent auditor. |

## Liverpool package internals
The core does not depend on any tool.

| File | Type | What it is |
|---|---|---|
| `METHOD.md` | 🤖 | The shared rulebook: folder layout, IDs, document format, phases and gates, modes, George's independence, source and exclusion rules, execution rules, hand-raise format, integrity rules, deliverables. Every agent reads it first. |

### `agents/` — the role instructions

| File | Type | What it is |
|---|---|---|
| `ringo.md` | 🤖 | Conductor: Soundcheck questions, mode choice, driving the phases, routing, hand-raises, report and deliverables. |
| `john.md` | 🤖 | Reader: what is relevant for testing, requirements with full excerpts, open questions, exclusions list. |
| `paul.md` | 🤖 | Designer and executor: test design from John's catalogue, execution, run sheets. |
| `george.md` | 🤖 | Auditor: audits the tests against the specification, recommends approval, verifies results. |

### `templates/` — blank forms

| File | Type | What it is |
|---|---|---|
| `00_context.md` | 👤 | Optional form where you give project context: glossary, system under test, rules of engagement. Copy it into `liverpool-work/` and fill it in. |
| `00_format.md` | 🤖 | Record of the document format chosen and the field mapping for a reference file. Ringo fills it. |
| `report.md` | 🤖 | Skeleton of the final report. Ringo fills it. |

### `templates/csv/` — column definitions of the working workbook
One header row each. The helper builds the workbook's sheets from them. You normally don't touch them.

| File | Sheet it defines |
|---|---|
| `requirements.csv` | Requirements |
| `open_questions.csv` | Open Questions |
| `exclusions.csv` | Exclusions |
| `test_cases.csv` | Test Cases |
| `findings.csv` | Findings |

The sixth sheet, Traceability, has no file: the helper creates it with formulas.

### `tools/`

| File | Type | What it is |
|---|---|---|
| `xlsx_tool.py` | ⚙️ | Spreadsheet helper (needs `pip install openpyxl`). Commands: `build`, `dump`, `set`, `trace`, `inspect`, `export`. The agents run it; you don't have to. |

### `guides/`

| File | Type | What it is |
|---|---|---|
| `adding_tools.md` | 📄 | What to do when an agent asks for a tool: kinds of need, how to add an MCP server, safety advice. |
| `method_flow.mermaid` | 📄 | Diagram of the whole method, from start to the signed report. Opens in any Mermaid viewer. |

## `liverpool-work/` — generated campaign output
Ringo creates this folder in **your project** when you start a campaign. It holds the results of one project:

| Item | What it is |
|---|---|
| `deliverables/` | **What you receive:** the approved test plan, the executed test document, the report and the evidence. |
| `00_status.md` | Where the campaign is: phase, mode, version, next step for you. |
| `00_context.md`, `00_format.md`, `00_capabilities.md` | Context you gave, the format chosen, and a log of what the agents can do. |
| `LM_<name>_v<N>.xlsx` | The working workbook (six sheets). |
| `old/` | Previous working workbook versions, kept under their original filenames. |
| `evidence/`, `scripts/` | Screenshots, logs and outputs; scripts the agents wrote to run tests. |
| `george_verdict.md`, `handraises.md`, `run_sheets.md`, `report.md` | George's recommendation, the log of hand-raises, run sheets (Plan-only), and the working copy of the report. |

## Which files do I actually need to touch?
1. Copy `AGENTS.md`, `liverpool/` and `.github/agents/` into your project.
2. Optionally fill in `00_context.md`.
3. Everything else is read by the agents, or is documentation.
