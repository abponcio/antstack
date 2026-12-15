---
name: session-handover
description: Save, resume or close substantial unfinished work using a scoped local handoff with verified state, acceptance evidence and the next authorized action.
---

# Session handover

**Start or save.** Resolve the owning workspace, repository and worktree. Use the workspace's existing local handoff convention or `.scratch/handoffs/<task>.md` in a verified local-only location. Reuse one note per task. Update it at meaningful milestones, before a pause, or when a new chat must resume the work. Small completed requests can stay in chat.

Write enough for a reader who has never seen the conversation:

- Objective, acceptance criteria, scope and authorization. For material choices record what was agreed, its scope, evidence and any condition for revisiting it. Distinguish pending proposals, superseded assumptions and blockers. Never carry a tentative idea forward as approval or a standing preference.
- Exact worktree and branch for each affected repository, starting revision when known, relevant changed files, and implementation status. Point to the owning design or spec when needed.
- Checks actually run and their results. Include open code, design, QA and UAT findings, subsequent fixes, retests and unverified criteria.
- Next authorized action and its dependencies. If user input is outstanding, preserve the exact decision and pause. Include a short restart sentence and the note's path when handing over.

Keep private company details inside their owning workspace. Use references to local artifacts where practical. Omit credentials, customer records and full logs.

**Resume.** Locate the matching note in that workspace. Verify the current checkout, branch, working changes, relevant artifacts and any changeable external state within authorized scope. Compare them with the note and the latest user direction. Resolve discoverable discrepancies, flag a material context conflict and clarify only if the intended outcome remains uncertain. Continue at the first unfinished authorized action.

**Close.** Reconcile every required criterion and open finding with the evidence. Keep the note current while any required result is outstanding. On completion, retain a required durable decision with its scoped owner. Retire the task's own local handoff under the workspace's archive or cleanup convention once it is safe to do so.
