# Workflow maintenance

This project maintains the personal Codex lead instructions, specialist role profiles and reusable skills. Read README.md for source-to-install mappings and VERIFICATION.md for current evidence.

Treat roles/, skills/, codex-skills/, templates/, routing.json and tools/ as reviewable sources. Pilot changes before promoting them. Compare installed copies and preserve intervening user edits. Scope approval for global behavior separately from project edits. Keep any fictional test data in a disposable project-local scratch folder.

For changes to the personal workflow, check the relevant recorded decision and verification evidence first. Update each affected rule at its mapped source, apply the authorized change to the installed copy, and run the drift check before reporting them in sync. For instruction, skill, or role delivery changes, also run the fresh-prompt check in README.md. Include the owning project override when the change is project-specific. For account-specific rules outside the checker, compare the affected wording directly.

## Local token pilot

Keep the same quality bar. Preserve required roles, independent review, acceptance criteria, safety checks and release gates. Keep model, reasoning and speed fixed during comparisons. Never trade missing evidence for fewer tokens.

- For a bounded check, read the relevant inputs together when independent. Keep full logs local and return the decisive evidence. Expand the search whenever uncertainty could change the verdict.
- Give specialists the smallest sufficient brief. Reuse the same specialist for related fixes when independence permits. Keep fresh assessments blind. Before another pass, name what changed or remains unverified. Carry evidence forward only for unchanged behavior under matching conditions.
- When context exceeds 100k input tokens per call or repeated calls stop adding evidence, check for redundant work. Narrow reads or prepare a concise handoff at a safe boundary. Preserve decisions, failed attempts and open checks. No automatic restarts, caps or skipped verification.
- For a measured trial, follow the matched comparison in README.md. Count all descendants and retries. Report regressions and incomplete runs.
