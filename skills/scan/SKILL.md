---
name: scan
description: Inspect a live page for accessibility violations and report observed DOM evidence. Use for a single-surface accessibility scan.
argument-hint: "[target|url]"
---

# Scan a page for accessibility issues

Resolve the URL, configured AccessLint target, or default from the owning project's configuration. Check that the target and fixture show the requested state. For a comparison between versions, follow the [accessibility diff skill](../diff/SKILL.md).

Use the project's installed AccessLint CLI and verify its supported options. Prefer an already authorized browser verification surface with a known debugging port. A shared browser or server remains running. If a dedicated browser is needed, use a supported launch method that gives this task an identifiable process or instance and an instance-specific stop operation. Record its handle, port and profile. Verify ownership before stopping it. A helper's “managed” flag alone cannot establish which task started it. If an owned or reusable browser is unavailable, use an available authorized accessibility audit connector or report the blocked live scan.

With the resolved CLI executable, a verified browser port and a ready selector appropriate to the page, run:

```sh
"$accesslint" scan "$target" --port "$port" --wait-for "$ready_selector" --format json
```

Omit the target argument when using the configured default. Apply the requested rule set, selector scope and AAA setting. Check the page and scanner outcome before interpreting the result.

Report the tested page, state and scope, counts by impact, and each violation's exact selector, evidence and proposed correction. Include source file and line only when available and verified. Automated findings cover the rules and states exercised. Record any additional manual checks separately.

On completion or interruption, close temporary tabs opened by this task and stop only the specific browser or preview it started. Retain a user's active preview. Keep other processes and profiles intact.
