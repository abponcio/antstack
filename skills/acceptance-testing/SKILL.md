---
name: acceptance-testing
description: Perform independent user acceptance testing on a running product, report observed outcomes, and retest failed journeys after remediation.
---

# User acceptance testing

Use the agreed business outcome, acceptance criteria, a reachable target version, a realistic test actor and authorized test data. Prefer an existing safe fixture and preview. The lead schedules any heavy checks and assigns access to the browser or app. The tester must be independent of the implementation and leave implementation files untouched.

For UI, start from the goal without a walkthrough. Before interacting, identify the next action, its scope and expected effect from the screen. Record any guess, wrong turn, hidden cue or coaching needed. If you already know the path, disclose that limit. A successful guided retry does not establish that the action was discoverable.

Enter through the user's normal starting point. Exercise the whole journey, including a relevant business edge case. Observe the downstream result that matters to the user, such as whether a saved change survives reopening the record. Record the environment, fixture identifier, action and actual result for each required criterion. Capture a screenshot when it helps someone reproduce a defect and is safe to share.

| Criterion verdict | Evidence |
| --- | --- |
| PASS | The tester exercised the agreed journey and observed the expected result. |
| FAIL | An observed result differs from the agreed one. Give expected and actual behavior, reproduction steps, and impact (blocker, major or minor). |
| BLOCKED | A required check could not be performed. Identify the missing environment, access, fixture, device or independent tester and what would enable the check. |

Return an overall FAIL if any required criterion failed, otherwise BLOCKED if any required criterion is unverified, otherwise PASS. Keep recommendations separate from defects. Source inspection and passing automated checks can support a finding but cannot establish an observed user journey. Track required human sign-off separately.

The lead sends failed criteria to the assigned implementer. After a fix the independent tester repeats the original failed journey on the updated target and checks any directly affected step. Keep the initial finding and the retest result together.
