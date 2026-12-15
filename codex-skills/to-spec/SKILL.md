---
name: to-spec
description: Synthesize agreed requirements into a proportional local spec, reusing existing decisions and publishing externally only when authorized.
---

# To Spec

Start from the agreed conversation, existing spec, relevant code, domain vocabulary, and ADRs. Use [efficient-task-slicer](../efficient-task-slicer/SKILL.md) to keep scope cohesive. Do not restart the interview.

For a clear small change, one short note can combine behavior, acceptance criteria, implementation scope, and checks. Larger or ambiguous work needs a durable spec. Reuse `docs/agents/issue-tracker.md` when present; otherwise write `.scratch/<feature>/spec.md`. Missing tracker setup is not a blocker.

Cover only what the task needs:

- Problem and intended user-visible behavior.
- Acceptance criteria traceable to an agreed outcome or verified constraint. Keep new defaults, safeguards and their tests with proposals. Preserve the scope and end condition of each approval. Leave unverified implementation status unknown.
- Agreed interfaces, real dependencies and the scope of approved decisions. For consequential choices include the rationale, strongest alternative and reason to revisit. Keep unresolved proposals and assumptions separate from acceptance criteria.
- A short test plan for the change. Name a successful example, a realistic rejection and what must stay unchanged, plus a nearby behavior to smoke-test where applicable. Identify where to observe each result, required project checks and any exclusions.

Include user stories only when they clarify distinct needs; do not expand a list for its own sake. Concrete paths or small contracts are appropriate when verified and useful. Ask about a test seam only when choosing it changes agreed behavior or acceptance, then follow the user's pause rules.

Do not publish issues, assign labels, commit, or request approval again merely because a spec was written. External publication follows the user's existing authorization and tracker workflow.
