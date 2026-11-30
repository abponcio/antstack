---
name: to-tickets
description: Break an agreed spec into verifiable value slices with real blocking dependencies; a cohesive small change can remain one local ticket.
---

# To Tickets

Read the supplied spec or agreed conversation and relevant code. Apply [efficient-task-slicer](../efficient-task-slicer/SKILL.md). Use project tracker instructions if present; missing setup does not block local planning.

Each slice must deliver useful end-to-end value or safely release in the background. Keep coupled callers and tests together. File count is a review-size guide, not a requirement to split. Use expand/migrate/contract only when needed for compatibility; do not introduce speculative prefactoring.

Record each slice's outcome, acceptance checks, scope, actual blockers, and permitted release or PR base. An atomic change can be one slice. For small clear work, combine this with the acceptance note rather than creating a separate ticket ceremony.

For larger work, save one file per ticket at `.scratch/<feature>/issues/<NN>-<slug>.md`, unless the project's existing tracker workflow specifies another local format. A useful ticket contains:

- What to build and how a user or check observes completion.
- Blocking tickets, or none.
- Acceptance criteria and relevant verification.

Present an unapproved material breakdown once. Existing approval of the plan or instruction to choose the split is sufficient; do not quiz the user about granularity by default. Ask only about a consequential unresolved choice and pause if asking.

Use a visual plan when requested or when interaction materially clarifies complex behavior or choices; it is not required for a settled small fix. Publish external tickets only within existing authorization. Preserve parent issues and assignments unless explicitly instructed otherwise.
