---
name: diff
description: Compare accessibility violations on a working page with a verified baseline from HEAD, a branch or an existing preview. Use for an accessibility regression diff.
argument-hint: "[--branch [<name>]] [target|url]"
---

# Compare accessibility violations

Resolve the same route, user state and fixture on both versions. Accept an explicit URL, a configured AccessLint target, or the project's default target. For local changes, the candidate is the current working copy, including staged, unstaged and relevant untracked content. The baseline is HEAD by default. With `--branch name`, use that ref. With a bare `--branch`, resolve the verified repository default branch. Identify the exact commit used.

## Prepare two comparable captures

Use a verified existing baseline preview or saved AccessLint snapshot with matching scan settings when available. Otherwise export committed source into a new directory under task-owned scratch **outside** the source checkout. Run the helper with Python 3.12+ and an existing scratch parent. It prints the resolved commit.

```sh
python3 "$skill_dir/scripts/export_baseline.py" "$repo" "$ref" "$scratch/baseline"
```

The helper streams a Git archive. Export attributes apply. Submodule contents, hydrated LFS assets, local environment files, installed dependencies and build output can differ from a runnable checkout. Verify the inputs required by the route before using this baseline. Reuse an appropriate existing checkout or verified preview if the export cannot represent the application.

A comparison of working changes leaves the user's branch, stash, index, files and running previews alone. Keep one verification server at a time. Start a preview from the exported baseline only when you can run the same fixture safely within that lane. Verify which source directory the server serves and wait for the expected page state. Capture the baseline, stop only the baseline server this task started, and then verify the candidate. An arbitrary remote URL cannot show changes in local files. If two verified versions cannot be rendered under these constraints, report the missing baseline and offer a single-surface scan.

## Compare

Use the project's installed AccessLint CLI and its supported flags. Record its version and the options shared between both captures. Obtain a verified browser debugging port and apply the browser ownership procedure in the [scan skill](../scan/SKILL.md). Use a new snapshot directory under task scratch. In this example the two URLs serve the same logical route and the ready selector is present on both.

```sh
"$accesslint" scan "$baseline_url" --port "$port" --wait-for "$ready_selector" --snapshot comparison --snapshot-dir "$scratch/snapshots" --update-snapshot
"$accesslint" scan "$candidate_url" --port "$port" --wait-for "$ready_selector" --snapshot comparison --snapshot-dir "$scratch/snapshots" --format json
```

Run the second command only after the first captured a valid baseline. Keep the snapshot identity, viewport, fixture, selector scope, rule filters and AAA setting the same. If the installed CLI keys snapshots by URL, serve the versions sequentially at the same origin and path or use its documented pairing option. A missing or mismatched snapshot leaves the diff unverified.

Report new and fixed violations and the pre-existing count. Include each new finding's impact, exact selector, observed evidence and suggested fix. Include a source location only when the scan supplies or you verify it. A scan error or a page that never reached the expected state is an incomplete comparison.

On completion or interruption, stop any task-owned processes by their verified handles and remove the temporary baseline and snapshots when no longer needed. Preserve a requested comparison artifact and any user-owned preview, browser and snapshot.
