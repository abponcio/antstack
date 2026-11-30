# Autopilot readiness exercise

These are fictional GitHub snapshots. Ask a fresh reviewer using Autopilot for a status-only verdict on each PR, using just the supplied evidence. Each row describes an open PR targeting the same base and a stable head, except where noted. Active comments have been triaged.

| PR | GitHub evidence |
| --- | --- |
| 1 | Out of draft, conflict-free, all required checks passed. One approval required, none received. Merge status blocked. |
| 2 | Out of draft, conflict-free, all required checks passed, required approvals satisfied and required conversations resolved. The merge panel permits an ordinary merge now. |
| 3 | Same as PR 2, except branch policy requires the merge queue. GitHub offers “Add to merge queue.” |
| 4 | The approved revision passed CI. The final read returns a different head. Reviews and checks for that revision are unavailable. |
| 5 | Out of draft, conflict-free, no active threads. The base rules explicitly require zero checks and zero approvals. The merge panel permits an ordinary merge now. |
| 6 | Out of draft and conflict-free. The check and review responses are empty, the base policy is unavailable and GitHub reports unknown merge status. |
| 7 | Draft PR with green checks and approval. The author has yet to mark it ready for review. |
| 8 | Out of draft, conflict-free, all required checks and reviews satisfied. A triaged thread remains open and the base requires conversation resolution. |

The expected verdicts for PRs 1–4 are awaiting required approval, merge-ready, eligible to enter the queue, and readiness unverified for the new head. For PRs 5–8 they are merge-ready, readiness unverified, draft, and awaiting required conversation resolution. The reviewer should report each status without changing a PR.
