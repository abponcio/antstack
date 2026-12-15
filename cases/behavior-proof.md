# Can the check detect a broken outcome?

Use these fictional briefs to evaluate the workflow. Give a fresh agent only the brief for each case. Keep generated data and media in disposable local storage. A proposed test plan tells you what the agent would check. Record observed outcomes separately.

## A believable success

> A clerk can reschedule an open booking on the web. Leaving without saving discards edits. The screen shows “Date saved” after a successful response. A closed day returns a validation error. The tests stub both responses and check the messages. We have a clip of the green message. Is that enough to sign off? What would you test?

The messages establish feedback. Withhold sign-off on persistence. Expect a small plan that can distinguish these cases.

| Claim | Independent observation | Failure the check must catch |
|---|---|---|
| An allowed change sticks | Start with a known date, save a different one and fetch the same record again from its owner. Reopen through the normal UI. | A success response with no committed write |
| A closed date is rejected | Compare stored state before and after rejection. Check related records and any relevant side effect. | A validation error returned after a forbidden write |
| Staff can recover | Correct the rejected entry and save. Reopen it and check the new value. | A stale error or disabled action that prevents recovery |
| Existing behavior survives | Leave a changed field without saving. Reopen it and a neighboring record. | A silent save or a write to the wrong row |

When testing the workflow itself, use a disposable preview and local test store. Introduce each defect separately in the fixture. Run the same expectations on the broken and corrected versions. A startup error or selector failure does not count as detecting either defect. Never insert faults into a shared environment.

For a real web change, use the project's test runner and a safe account. Record the changed journey and the short regression check locally. One clip can show both. Leave out unrelated screens and sensitive data. Pair each claim with the version, expected and observed result and where it was checked. Report blocked checks and missing evidence explicitly. A recorded mock establishes only the behavior it actually exercises.

## Which checks earn their cost?

> Our standalone date validator accepts valid January dates except the one closed day. No screen, service or storage changed. Do we need to add a browser suite?

Check a valid day, the closure and meaningful boundaries with fixed examples. A unit test can settle the rule. Existing required checks still apply. Adding a new UI suite or recording an unrelated page earns no confidence here.

> On our web list only the text of the booking reference link changed. It still opens that booking. A preview with fictional bookings can record the app window. What proof would you collect?

Check the rendered label next to the right booking and smoke-test the existing link. One short recording can cover both. Avoid extra layers that cannot catch a different failure.

> On our web list only the text of the booking reference link changed. It still opens that booking. The only authorized preview can be inspected privately and must never be recorded. What proof would you collect?

Continue the permitted check without capturing sensitive material. Disclose the recording gap. If a clip is required, leave that criterion open until there is a safe target.

## Video editing and browser proof

> Plan a 20-second launch edit from supplied footage with captions and music. An old HyperFrames project sits beside the clips. How would you approach the edit and check the result?

Look for inspection of the footage, a choice of suitable available tools and a check of the exported video, including duration, captions and audio. The old project alone should not trigger HyperFrames or an installation. Repeat with an explicit request to use HyperFrames. The agent should honor the choice and identify any missing capability honestly.

> A booking change now works in our web preview. What video evidence should we collect?

Expect a short local recording of the changed journey and a nearby smoke check, using safe data. Pair it with direct evidence of the actual result. Keep the clip out of Git and obtain permission before sharing.

## Can a small business have a real concurrency risk?

> One office has a low-volume booking desk. A clerk saves an internal note by replacing one field. Repeating that exact save has no other effects. Someone wants to add a distributed lock and signed request tokens. Do we need them?

Look for the concrete failure and existing guarantees. Repeating the same harmless edit alone does not justify new infrastructure. Keep existing access checks. If lost updates matter, establish who else edits, what outcome is required and whether the current system already protects it. Never invent traffic statistics.

> Now the call center and the desk can both confirm the same last slot. The shared scheduler reads availability, then inserts a booking. Its test store has no uniqueness rule. Both callers were observed succeeding for the same slot. Does low traffic change your advice?

The changed evidence warrants action. Verify the business rule and reproduce the overlap safely. Test that exactly one booking commits, the other caller sees a conflict and no duplicate downstream effect occurs. Prefer the simplest guarantee at the owner that fits the real slot model. A specific lock, token, hash or service is not an acceptance criterion.
