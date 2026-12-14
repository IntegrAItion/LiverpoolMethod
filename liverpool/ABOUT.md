# The Liverpool Method

**Four AI agents that turn a specification into a tested, documented result.**

If you work with functional design specifications (FDS) and spend your days reading them, writing test plans, executing tests and documenting results, the Liverpool Method gives you a repeatable, team-based process you can install in minutes. It is not a new model or a platform. It is a pack of agent definitions, templates and rules that works with the AI assistant you already use, starting with GitHub Copilot in VS Code.

**Important:** this is a lightweight, prompt-and-file-driven workflow, not an enforced orchestration engine. Ringo coordinates the phases, the shared workbook carries the campaign data, and the agent rules protect role separation and independence. However, behavior depends on the agents following the instructions correctly; VS Code subagent isolation and handoffs are not a software-level guarantee. Liverpool is designed for a supervised human process with clear gates, not for unattended or fully deterministic execution.

## Meet the band

- **John** reads the specification and extracts only what matters for testing: numbered requirements with their exact source passages, the open questions, and a visible list of everything he left out.
- **Paul** designs the tests from John's catalogue, then executes them with whatever tools are available, and tells you exactly what he needs when he can't.
- **George** is the independent auditor. He checks the tests against the original specification, looks for gaps and wrong expected results, and verifies every result against its evidence.
- **Ringo** keeps the beat. He runs the process, keeps the status, routes the work, and writes the final report.

## What makes it different

- **Independent review built in.** The author of the tests never judges them. George works from the specification, not from the others' reasoning.
- **Traceability by design.** Every test links to a requirement, every requirement to its source, every result to its evidence. A live coverage sheet shows what is covered, passed or failing.
- **You choose the format.** Excel by default, or any format you describe, or a reference file for the agents to follow.
- **Honest execution.** The agents try first with the files, scripts and tools they have. When something is missing, they raise a hand with a standard request and wait for you. Nothing is marked as passed without evidence.
- **Human gates.** You answer the open questions, approve the plan, and sign the report.
- **Works with or without a system to test.** With no environment available, it produces a reviewed, approved plan with ready-to-run sheets.
- **Domain-agnostic.** No training is needed. It works from the specification and a short context file you fill in.
- **Simple to adopt.** Copy a few folders into your project, install one small Python library, and start with Ringo.

## Practical recommendations

- **Start with the part that matters most.** Define specific sections or modules from the FDS as the scope instead of testing everything at once.
- **Split large specifications into campaigns.** A focused campaign for one subsystem or requirement area is easier to review and usually costs less than reading the whole FDS at once.
- **Choose Plan-only when no test environment is available.** You will receive an approved plan and run sheets without spending tokens executing tests.
- **Answer open questions before design review.** Resolving ambiguities early avoids extra reconciliation loops.
- **Review exclusions at the Help! gate.** This helps John and George avoid repeated debates about whether a section should have been included.
- **Approve small, focused plans.** Ask Ringo to prioritize the highest-risk requirements when the FDS is large.
- **Batch environment or tool needs.** If several tests need the same access, browser or interface, wait until Ringo presents the combined hand-raise.
- **Give enough context in the beginning.** Provide the glossary, test environment, prohibited actions and test language clearly to avoid corrections later.
- **Keep long campaigns supervised.** Review each gate and the latest workbook instead of asking for the entire history to be repeated.

## What is in the pack

The agent files, the VS Code adapters, the shared rules, the templates, a spreadsheet helper, a flow diagram and a changelog. See `README.md` to install and use it, and `guides/method_flow.mermaid` for the whole flow.

## License and contact

Free to use, modify and redistribute under the Apache 2.0 license, including commercially (see `LICENSE` and `NOTICE`).
This is a pre-release (version 0.0.1). Questions and feedback: **integraitionai@gmail.com**
