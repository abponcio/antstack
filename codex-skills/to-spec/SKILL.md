---
name: to-spec
description: Synthesize agreed requirements into a proportional local spec, reusing existing decisions and publishing externally only when authorized.
---

# To Spec

Start from the agreed conversation, existing spec, relevant code, domain vocabulary, and ADRs. Use [efficient-task-slicer](../efficient-task-slicer/SKILL.md) to keep scope cohesive. Do not restart the interview.

For a clear small change, one short note can combine behavior, acceptance criteria, implementation scope, and checks. Larger or ambiguous work needs a durable spec. Reuse `docs/agents/issue-tracker.md` when present; otherwise write `.scratch/<feature>/spec.md`. Missing tracker setup is not a blocker.

Cover only what the task needs:

- Problem and intended user-visible behavior.
- Acceptance criteria and relevant failure paths.
- Agreed interfaces, implementation decisions, and real dependencies.
- Meaningful tests at existing public seams, required project checks, and exclusions.

Include user stories only when they clarify distinct needs; do not expand a list for its own sake. Concrete paths or small contracts are appropriate when verified and useful. Ask about a test seam only when choosing it changes agreed behavior or acceptance, then follow the user's pause rules.

Do not publish issues, assign labels, commit, or request approval again merely because a spec was written. External publication follows the user's existing authorization and tracker workflow.
