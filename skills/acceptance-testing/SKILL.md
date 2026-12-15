---
name: acceptance-testing
description: Perform independent user acceptance testing on a running product, report observed outcomes, and retest failed journeys after remediation.
---

# User acceptance testing

Use the agreed business outcome, acceptance criteria, a reachable target version, a realistic test actor and authorized test data. Prefer an existing safe fixture and preview. The lead schedules any heavy checks and assigns access to the browser or app. The tester must be independent of the implementation and leave implementation files untouched.

For UI, start from the goal without a walkthrough. Before interacting, identify the next action, its scope and expected effect from the screen. Record any guess, wrong turn, hidden cue or coaching needed. If you already know the path, disclose that limit. A successful guided retry does not establish that the action was discoverable.

Enter through the user's normal starting point on the target build. Match each claim to a direct observation.

- Complete the changed task. Check persistence through a fresh read or inspect the actual downstream effect. A toast, HTTP status or mocked call alone is insufficient. Clearly label simulated dependencies.
- Exercise a realistic rejection where applicable. Establish the initial state, check the refusal and verify that protected records and side effects did not change. Check recovery if relevant. Never trigger a real charge, message or destructive action without authorization.
- Smoke-test the nearest existing behavior that shares the changed path or data. Choose it by regression risk. Record it separately from the changed behavior even if one journey covers both.

For browser work, coordinate short local recordings of the changed journey and smoke check on the lead's browser lane. One recording can cover both. Use safe fixtures and frame only the relevant app. Keep sensitive data, credentials and unrelated screens out. If recording is unsafe or unavailable, continue safe checks and name the missing evidence. A screenshot can supplement the observations. Keep recordings out of Git. Uploading or posting requires explicit permission.

State the version, environment and safe fixture identifier once. Give each criterion a short expected vs observed result and an evidence reference. Use timestamps for clips. Inspect only relevant moments, requests or log excerpts. Reuse results for the same build, data and conditions. Do not replay a journey just to make a second recording. Track missing recordings separately from the behavior verdict. If the agreed evidence is required and unavailable, mark that requirement blocked.

| Criterion verdict | Evidence |
| --- | --- |
| PASS | The tester exercised the agreed journey and observed the expected result. |
| FAIL | An observed result differs from the agreed one. Give expected and actual behavior, reproduction steps, and impact (blocker, major or minor). |
| BLOCKED | A required check could not be performed. Identify the missing environment, access, fixture, device or independent tester and what would enable the check. |

Return an overall FAIL if any required criterion failed, otherwise BLOCKED if any required criterion is unverified, otherwise PASS. Keep recommendations separate from defects. Source inspection and passing automated checks can support a finding but cannot establish an observed user journey. Track required human sign-off separately.

The lead sends failed criteria to the assigned implementer. After a fix the independent tester repeats the original failed journey on the updated target and checks any directly affected step. Keep the initial finding and the retest result together.
