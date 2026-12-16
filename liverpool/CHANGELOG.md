# Changelog

Format: [Keep a Changelog](https://keepachangelog.com). Versioning: [Semantic Versioning](https://semver.org).

- **MAJOR** (2.0.0): changes that break existing projects — renamed/removed workbook columns or sheets, changed phases or gates.
- **MINOR** (1.1.0): new features that keep existing projects working — new adapters, new modes, new optional columns.
- **PATCH** (1.0.1): fixes and wording improvements in agent files, templates or the helper.

The installed version is in `liverpool/VERSION`. Ringo records it in `liverpool-work/00_status.md` and in every report.

## [0.0.1] - 2026-12-13

First pre-release (VS Code edition).

### Added
- Four agents: **Ringo** (conductor), **John** (reader), **Paul** (designer and executor), **George** (independent auditor).
- Shared rules in `liverpool/METHOD.md`: phases, gates (Help!, Ticket To Ride, Let It Be, Get Back, The End), independence rule, source rule, execution rules, hand-raise format, integrity rules.
- Document format question at start (default: Excel workbook; described format; or reference file).
- Excel workbook model: Requirements, Open Questions, Exclusions, Test Cases, Findings, live Traceability.
- John extracts only what is relevant for testing, with full source excerpts and an auditable Exclusions list.
- Paul designs from John's catalogue only; missing details become questions to John.
- George audits the tests against the specification in both directions and verifies every result.
- Findings carry a **Cause** (Test, Catalogue, Spec, System) and are routed accordingly.
- Previous working workbook versions are archived under `liverpool-work/old/` when a new version is created.
- The human reviews findings and authorizes every reconcile loop before it starts, including the first; updated findings are reviewed after each re-check.
- Execution is "try first, ask just in time" with a standard hand-raise format.
- **Plan-only mode** for projects with no system to test against (run sheets instead of execution).
- Spreadsheet helper `liverpool/tools/xlsx_tool.py` (build, dump, set, trace, inspect).
- VS Code custom-agent adapters in `.github/agents/`, `AGENTS.md`, templates, guides and a Mermaid flow diagram.
- `liverpool-work/deliverables/` folder with fixed file names, an `export` command in the helper, and a closing message from Ringo listing the deliverables.
- `FILES.md`, a guide to every file in the pack.
- `ABOUT.md` describing the offering, `LICENSE` (Apache-2.0), `NOTICE`, `VERSION` and this changelog.
