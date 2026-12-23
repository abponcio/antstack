# Engineering quality

Keep routine, low-risk changes small. Follow the closest good example, check the changed behaviour and stop. No score, new meeting or extra reviewer. A one-line permission or money change can still be material.

Use the existing plan and review for material changes. When planning, name the user outcome, the closest working example and what could go wrong if copied. Pick only the affected areas below and one observable check for each. Include the outcome and how it was tested. One test can prove several things. Pass the relevant checks and sources to whoever implements or reviews the work.

| Area | What earns a pass |
|---|---|
| Behaviour | Follow a real input from entry to result. Check what the person sees, what persisted and what must remain unchanged on rejection. |
| Design | Locate the owner of the rule. Compare the simplest change with the strongest practical alternative when the choice matters. Keep one implementation of the rule. Remove a layer if deleting it costs callers nothing. |
| Code | Match domain names, units, file placement and framework conventions to the guide and a maintained neighbour. Resolve conflicts against consumers and tests. Explain an exception only when it matters. |
| API | Check the actual caller's request, response, error handling and access. Cover existing clients. Verify rows and totals together, including a match beyond page one when relevant. |
| Data | State what one row represents, its key and any constraints. For a schema change check existing rows, old and new writers, rollout and how to recover the data. Dropping a constraint cannot restore deleted rows. |
| Performance | Compare equivalent results at realistic sizes. For growing lists check filters, order and limits at the database, query count and payload. Inspect a plan when scan cost or index choice matters. A small response can hide a full scan. |
| Safety | Try the relevant wrong actor, retry, late response or partial failure. Check the protected record or side effect. Keep sensitive data out of responses and logs. |
| Tests | Identify a plausible broken version. Show which check would catch it and why. Use real boundaries for storage and integration claims. Check a nearby flow. |
| Release | When shipping, tie required checks to the candidate version. Verify deployment order, a live success signal and recovery. Separate pre-release evidence from checks that require a deploy. |

For a detail view, open a valid record outside the first page with an empty cache. Trace the identifier to a scoped lookup. A shared route is fine when the query selects that record directly. For a list, compare the fields and rows displayed with those read at the database. Include background counts and repeat requests. Preserve filter and total accuracy when moving pagination. For a shared aggregate, check whether a single read can replace repeated per-row requests.

For UI work follow the project's design and browser checks. Trace what loads on entry, what can wait, and what refreshes after a write. If a write can invalidate a pending read, try finishing the old read before the next screen opens and after the refresh. Verify the visible result and that current requests still share work when intended.

## Scoring

In the existing findings-first review, count **proved areas / applicable areas**. Give each area one short evidence reference. Mark a defect **failed** and missing evidence **open**. Count an area only when all its material checks pass. Add newly discovered risks and explain any scope reduction. The lead reconciles the result after fixes. A suitable one-line summary is “3/4 proved. API open until the older client reads page two.” Keep the details with the checks.

Any failed or open material check requires NEEDS CHANGES for that scope. Existing review, authorization and release rules still apply. A full score alone cannot grant approval. Leave optional improvements out of the denominator. Never require a cache, index, service, metric or extra test without a credible failure it addresses.
