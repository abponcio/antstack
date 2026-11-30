---
name: implement
description: Implement agreed behavior or tickets with the smallest complete change, focused verification, and a review of the full task diff.
---

# Implement

Use the agreed spec, tickets, or concise acceptance note. Start at the first incomplete stage; do not reopen settled decisions. Follow the design decision and proof in the global Engineering workflow. Check the agreed contract at its real caller and data owner. Use TDD when it adds confidence at agreed public interfaces.

Record the owning Git root, starting commit, and pre-existing changes when working in a repository. Preserve unrelated work. Implement the next agreed useful slice with all affected callers, validation, fixtures, and meaningful tests. Revisit slice boundaries when scope materially grows.

Run focused checks while editing and required project checks under the laptop's sequential, one-worker, bounded-memory limits. No automatic installs, indexing, or duplicate preview servers merely to follow a template.

Review the full task-owned change using [code-review](../code-review/SKILL.md), including committed, staged, unstaged, and relevant new files. Include correctness and simplicity in one consolidated report; fix actionable findings and recheck affected behavior. Execute the final relevant checks and full suite when feasible. Report real results and specific gaps.

Commit, push, create PRs, publish issues, merge, and deploy only as authorized by the user and repository policy. Completing implementation does not imply those actions.
