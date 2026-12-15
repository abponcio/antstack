---
name: efficient-task-slicer
description: Slice planned work into small releases or stacked (threaded) PRs only when each slice delivers useful value or can safely release in the background. Always use during work planning and reapply when implementation scope grows. Keep cohesive tasks as one slice when splitting has no useful or safe release boundary.
---

# Efficient Task Slicer

Make the next change easy to understand, verify, and ship. Plan the whole outcome, but implement and review it in small complete slices. Do not build one large diff and leave splitting until the end.

The eligibility rule is: a slice either **delivers useful value** or **can safely release in the background** ahead of later work. Background work may have no visible benefit yet, but must preserve existing behavior and data without needing a future slice to make the deployed state safe. File count, layer, owner, or a tidy diff alone never qualifies work as a slice. If neither condition holds, keep the work together.

## When to run

- Always apply during work planning, including `to-spec` and `to-tickets`. Reuse agreed decisions and artifacts; this skill supplies slice boundaries within the existing development cycle.
- Reapply before expanding an active slice: more than about five changed files, another behavior or owner, a newly discovered dependency, a large diff within one file, or unrelated cleanup are signals to check scope.
- If the task is already small and cohesive, keep one slice. Do not manufacture extra tickets, PRs, or process.
- Planning is read-only against application code and external services. This skill alone does not authorize branches, commits, publishing issues or PRs, merges, or deployments. Carry forward existing authorization rather than asking again.

## Establish the real scope

Read the goal, agreed acceptance criteria, relevant code, callers, tests, fixtures, configuration, and ownership boundaries. Use targeted searches or an existing dependency graph; do not build an index just to slice a small task.

For existing work, record the starting commit, base branch, and pre-existing changes. Include task-owned committed, staged, unstaged, and untracked work. Identify independent concerns even when they share a file. Protect concurrent work and preserve a recoverable snapshot, including relevant untracked files, before rearranging changes.

List the behaviors required for the full outcome and their actual dependencies. Distinguish dependencies needed to develop, merge, deploy, and enable behavior; sharing a directory or reviewer is not itself a blocking edge.

## Choose the smallest complete slices

- Give each slice one clear outcome: one targeted fix, one usable behavior, or one necessary compatibility step. A reviewer should be able to describe it in a sentence.
- Use roughly 3–5 changed files as a review-size guide, never an eligibility rule or hard limit. Show tests, fixtures, generated files, and lockfiles in the count. Prefer a larger useful or safely releasable slice over smaller fragments that satisfy neither condition.
- Keep the fix, affected callers, validation, and regression tests together. Do not split into arbitrary batches of five files or separate schema/API/UI/test layers that cannot work safely on their own.
- Use independent behavior, risk, or ownership to find candidate boundaries, then apply the eligibility rule. Defer unrelated cleanup and cosmetic changes; do not manufacture a slice for them merely because they can be separated.
- Order dependencies before consumers. Prefer useful, safe changes over speculative scaffolding. Add compatibility steps only when they let subsequent slices land safely.
- Every mergeable slice must pass its relevant checks and leave supported behavior intact. Every separately released slice must also be safe in production with components deployed in their permitted order.
- For contracts or migrations, use expand, migrate in small safe batches, then contract when callers and data are ready. A hidden feature is not automatically deployment-safe; verify old/new interoperability and existing flags before relying on them.
- If an atomic change legitimately needs more than five files, explain the coupling and propose the smallest safe unit. Never omit callers or tests to meet the target. If no safe small mergeable split exists, say so; intermediate commits on an integration branch are review checkpoints, not independent releases.
- Map every required acceptance criterion to a slice. Put remaining work in explicit later slices; slicing must not quietly drop it.

## Choose how slices land

Honor an agreed delivery mode. Otherwise recommend the least dependent safe arrangement and explain why.

**Separate releases:** Each slice merges to the actual default branch and can deploy safely on its own. Verify the deployed slice before moving to the next release. Independent PRs should use the default branch as their base.

**Stacked / threaded PRs:** Use a stack only for real dependencies. Base a child on its parent branch so its review diff contains only that child's changes. Apply the eligibility rule to each cumulative state with its ancestors landed: it must deliver value or safely release in the background without needing a later PR to make it safe. Record parent PR/base, merge order, and whether the slice provides value immediately or remains safely disabled until later slices land. After a parent merges, update the child's base/history using the repository's workflow, inspect for leaked parent changes, and rerun affected checks. Do not rewrite shared history without authorization.

Mixed plans are valid: independent fixes can release separately while a dependent feature uses a short stack. Do not create chains between otherwise independent slices. Small PRs do not themselves prove that production can be released incrementally.

## Present a concrete plan

Use the smallest presentation that makes the outcome, useful slices, real dependencies, and acceptance checks clear. A concise acceptance note is enough for clear small work. For a visual plan, use the scenario guidance in the engineering workflow. Walk the real journey end to end and highlight the first point where the user would see a different outcome. Include release detail only when it affects the decision. Do not repeat the plan in several formats.

When comparing releases, keep estimates, dependencies and verification beside the slice they affect. A table can help with several slices.

| Slice | Value or safe background release | Estimated files / scope | Depends on / PR base | Acceptance and checks | Delivery |
| --- | --- | --- | --- | --- | --- |
| 1 | Useful outcome, or why background release is safe | Named areas, including tests | None / default branch | Observable result and relevant checks | Separate release or stack root |
| 2 | Next useful outcome, or why background release is safe | Named areas, including tests | Slice 1 only if required | Observable result and relevant checks | Separate release or child PR |

Estimates are provisional until code is inspected. For each slice, state the specific value it delivers or the evidence that background release is safe. Show why any slice exceeds the review-size guide, what is deliberately deferred, and the release/activation order. For each production slice, add the material compatibility risk and rollback or recovery approach. Add exact filenames when useful for review; keep durable tickets focused on behavior.

A settled small change can use one acceptance note. When a larger change needs durable planning files, reuse the existing spec and ticket format. If the project has none, save the spec at `.scratch/<feature>/spec.md` and one ticket per slice under `.scratch/<feature>/issues/`. Keep tracker publication within existing authorization.

If materially different outcomes remain plausible after checking the evidence, ask one question about the intended result and pause. Once the outcome is clear, place unresolved choices beside the slice they affect with a recommendation and its reason. Show proposed delegates' responsibilities and handoffs before launch when delegation is authorised. Use the host's documented follow-up action to submit choices when supported; otherwise use native question inputs with matching labels. Preview selections and saved widget state are not approval. Use a visual when it materially clarifies the choice. A simple question can go directly on a question card. Preserve the user's pause rules.

Resolve material scope or release choices before implementation. A clear authorized request, existing approved plan, or explicit instruction to choose the split is sufficient; do not request another approval for routine decomposition or unchanged decisions. If asking a question, pause the task until the answer arrives. Once the necessary decisions are settled, proceed; do not create speculative questions or extra planning rounds.

## Keep the implementation sliced

1. Implement only the next agreed slice, including its tests and necessary callers. Preserve unrelated changes. Stage named files or hunks when committing is authorized.
2. Review the complete slice against its acceptance criteria, including uncommitted and new task files. Apply the required correctness and simplicity reviews, fix findings, and execute final relevant checks. Run heavy verification sequentially under the laptop limits; slicing never excuses omitted required checks.
3. Present the slice's actual diff scope, behavior, review outcome, test results, and deferred work. In release mode, complete authorized release gates and live verification; in stack mode, provide a clean parent-relative review checkpoint. When creating a PR, attach it to the current chat using the available artifact tool.
4. Move to the next slice only after the current slice's agreed review/release gate is met. If execution of the full plan is already authorized, continue without repeated permission questions. If user review is required, wait for it.
5. If scope grows, stop adding changes to the active slice and revise the remaining plan. Keep completed slices intact, move independent work into later slices only when it meets the eligibility rule, and seek agreement only for materially changed scope or gates. If no useful or safe release boundary exists, explain why the active slice must grow. Do not hide growth behind a larger commit.

For already-large work, map each task-owned hunk to a slice before moving it. Preserve everything, separate shared-file hunks carefully, and validate each resulting base and diff; file-level cherry-picking is insufficient when a file contains multiple concerns.

## Boundary examples

- A payment retry fix, a delivery UI update, and invoice cleanup are separate concerns even if requested together. Release the independent fix first with its regression test; do not impose a dependency on the other changes.
- A new optional API field and the UI that consumes it can form two PRs when old clients remain supported. The API can release first; the UI must tolerate the allowed deployment states. Remove compatibility only after remaining consumers are migrated.
- Two three-file batches that each leave the app broken are not slices. Keep them together, even if the resulting six-file change is larger than the review-size guide.
- A shared function signature change affecting eight callers may need one atomic slice. A compatibility adapter is useful only if safe caller batches justify its extra code; do not invent an adapter merely to hit five files.
