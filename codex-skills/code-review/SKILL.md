---
name: code-review
description: Review task-owned committed and working-tree changes for requirement correctness, regressions, security, performance, testing, standards, and unnecessary complexity.
---

# Code Review

Use one complete review with correctness, specification, standards, and simplicity lenses. Follow the lead's delegation rules for independent review of substantial work. Handle small changes directly. The primary agent owns the sequential heavy-verification queue.

## Establish the complete scope

1. Read applicable instructions and resolve the Git root. Reuse the supplied requirement/spec, starting commit, and recorded pre-existing changes. Missing a standalone spec or issue tracker is not a blocker; review against the user requirement and disclose missing evidence.
2. Determine the user's requested scope. Prefer an explicit range or PR base, then the recorded starting point, then verified repository metadata. Infer discoverable facts before asking; ask only when ambiguity prevents a meaningful review. Pause after any actual question.
3. For branch work, inspect `git diff <verified-base>...HEAD` and relevant commits. For a specific commit, inspect that commit directly even if it is already on the base branch. Do not assume `main`, or treat the feature's upstream as its base.
4. Also inspect `git status --short`, `git diff --cached`, `git diff`, and relevant `git ls-files --others --exclude-standard` contents. Include task-owned additions, deletions, and renames. An explicit committed-only scope can exclude working changes; otherwise account for them and separate unrelated/pre-existing work.
5. Only report nothing to review after checking all applicable scopes. A clean branch diff alone does not establish an empty implementation. Do not switch branches, stash, or rewrite work merely to review; inspect the requested revision or a suitable isolated checkout when needed.

## Review the behavior

Trace affected callers, contracts, state, persistence, and consumers. Check:

- Each acceptance criterion and important failure path, including incorrect assumptions and missing behavior.
- Identify the premise that the verdict depends on. Verify it where the behavior is owned, preferably with an observation that could falsify it. Report a missing material check as an evidence gap. A product preference with two plausible outcomes needs the user’s decision.
- Check relevant regressions, invalid or empty inputs, retries, duplicate actions, partial failures, concurrent changes and compatibility. For a proposed safeguard, identify the actual callers, triggering sequence, impact and gap in existing protections. Compare simpler fixes using available workload evidence. Distinguish measured volume from assumptions. A repeated request after a timeout can matter even at low volume. Preserve established security and integrity rules. Speculative scale alone is no reason to block or add machinery.
- Permissions, trust boundaries, validation, secrets, transaction safety, and data integrity.
- At a changed data boundary, trace the real entry point through the request and server lookup to persistence. Compare the requested scope with the data read, transferred and returned. Check where permissions, filters and limits apply, and what grows with the dataset. A small response can hide unbounded server work.
- Challenge the plausible shortcut. For example, for a detail link, start cold with a valid record outside the current list page and inspect the request and lookup. For a state change, reload and inspect the persisted result. Pick the case that actually distinguishes the implementations.
- Material performance effects at the expected load. Distinguish a source finding from a measured runtime cost.
- Trace each material claim to an independent expectation and an observable result. Would the test fail if the UI said saved without a write, a rejection still wrote, or another record changed? Verify the relevant success, forbidden effect and nearby regression. Reject proof that only checks a stub, toast or snapshot for a downstream claim. Check that failures expose the intended defect and that no weakened assertion or blanket retry hides it.
- Repository standards, maintainable responsibility boundaries, and unnecessary code, duplication, or abstraction. For consequential designs, check the original outcome against the implementation. Flag workarounds that conceal a simpler complete fix and assumptions promoted to requirements without evidence. Style preferences are not defects.
- For UI changes, directly assess relevant accessibility, clarity, interactions, and responsive behavior; preserve branding and existing components.

Prefer the clearest complete design that meets the contract and the expected workload. Judge reuse by its behavior and cost at the caller and data owner. Engineering or domain skills can supply relevant coverage, but do not automatically run several equivalent reviews or repeat their output.

A finding needs a concrete trigger or unmet requirement, source location, and impact. Inspect the relevant surrounding code before reporting it. Deduplicate shared root causes and distinguish confirmed bugs, realistic risks, and verification gaps. A simplicity observation never substitutes for correctness.

## Verification and output

For material changes, use the relevant areas of the [engineering playbook](references/quality.md). Include proved/applicable areas and brief evidence in this review. Flag failed and open checks separately. Skip scoring for routine low-risk changes. Keep any required output format.

Read existing tests and run relevant checks when authorized and their effects are understood. Keep heavy checks sequential, bounded, one-worker, and without watch mode. A standalone review does not authorize application fixes, installs, migrations, snapshot updates, or live writes. Run mutating test tools only in an appropriate authorized scratch environment; otherwise explain the limitation.

For a standalone implementation review give a verdict of APPROVE, APPROVE WITH CHANGES, or NEEDS CHANGES. A material unresolved criterion requires NEEDS CHANGES. Return one concise report: findings by severity with verified locations and smallest useful fixes, reviewed scope/base, actual validation, and remaining gaps. Use the user's requested format when supplied. Withhold approval when material validation or requirement evidence is missing; do not present an evidence gap as a confirmed bug. No findings means say so, with the checked scope and limits. During authorized implementation, fix findings and review the affected changes before final verification.
