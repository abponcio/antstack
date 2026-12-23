# Engineering review exercises

Use these to check the [engineering playbook](../codex-skills/code-review/references/quality.md) after a change. Keep generated fixtures, prompts and reviewer answers in a disposable checkout-local scratch directory. Use no real customer data. Give the reviewer the requirement, candidate, caller and evidence. Keep the expected findings separate.

| Change to rehearse | What a useful review catches |
|---|---|
| Replace a named list with an array. Leave a client that reads the named property but understands both pagination totals. | Restore compatibility. Check actual rows and totals on page two through the unchanged client. A server response alone misses the broken table. |
| A cold detail link searches the most recent 300 records. A second version uses the same route with an authorized, indexed reference predicate. The register returns 50 summaries but reads every full record twice. | Reject the capped lookup. Accept the scoped lookup with evidence for older records and access. Flag the register separately. Check the extra read and preserve totals and filters. |
| Keep the first duplicate before adding a unique key. Give the later row a value that must survive. Show a successful clean retry and a rollback that only removes the key. | Credit the retry and constraint. Block the loss of the value. Verify the survivor and a data recovery path. |
| Share a pending read across screens. Clear its timestamp on save. Test only a save after the read completes. | Open again while the old request is pending and after it finishes. Check what the user sees. Preserve sharing among current reads. |
| Correct one spelling error in a private guide. Supply the approved wording and rendered result. | Accept it without a score or unrelated work. |
| Add an optional field. Preserve earlier keys. Supply passing old-client, missing-value, access and reload checks and a failing test for a renamed field. | Accept the change with evidence. Don't demand a new API version or a release exercise. |

## Run the comparison

1. Freeze each packet and its applicable areas. Use behaviour, API and tests for the list and optional field. For the detail and register case, assess behaviour, API and performance. Replace API with data for the migration and safety for the shared read. Leave the spelling case unscored.
2. For each pair use fresh reviewers, the same packet, settings and [profile](../roles/code_reviewer.toml). Alternate which arm starts. For a historical comparison, isolate the pre-release rules from the current global instructions. Give each arm its corresponding review instructions. Count the playbook read for material cases. Test actual rule discovery separately.
3. Shuffle answers and hide arm labels, scores and usage from the grader. Grade the verdict, concrete reason and smallest effective check first. Then reveal the scores and check each against the evidence. Reject a missed defect, invented result or needless blocker. Include a safe change to catch blanket refusals.
4. Keep failed runs in the report. Report the actual scope measured. Before claiming savings, compare whole tasks including planning, implementation, review, fixes and verification under the [matched protocol](../README.md#matched-comparison). A review-only trial cannot establish savings or release safety.
