# antstack

Antstack maintains my personal Codex engineering workflow. Describe the change in ordinary language from the owning checkout. The lead traces the real caller, decides what evidence would distinguish a correct design from a shortcut, implements a complete slice and verifies it through the user’s entry point. A small fix can use one acceptance note. A consequential change gets an independent review and the appropriate runtime check.

When a request mixes a problem with a proposed fix, the lead checks what goes wrong for the user. For substantial architecture choices, a fresh architect gets the business goal and binding constraints before hearing tentative solutions. The lead compares the alternatives, recommends one and explains when to reconsider. The [engineering judgment exercises](cases/engineering-judgment.md) check both pushback and agreement.

If a proposed fix depends on a guess, find an observation that could disprove it. After two failed fixes that share a premise, test that premise before trying another patch. When the missing fact is a product decision, the user decides. The [repair example](cases/assumptions.md) exercises both cases.

The assumption checks draw on pstack’s [Attack the Premise](https://github.com/cursor/plugins/blob/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/principle-attack-the-premise/SKILL.md) and [Blast Radius](https://github.com/cursor/plugins/blob/4d5593ed7f5d978ab643800443aad3d8c131d289/pstack/skills/blast-radius/SKILL.md).

## When a task gets stuck

The lead checks the likely cause and handles routine fixes. If a quick action from you would save a long detour or preserve the evidence you need, expect a specific request before work continues.

> The database test cannot start. Docker Desktop is closed and only you can launch it here. Could you open it and tell me when it’s ready? I’ll check the database connection and rerun the original test.

The [examples](cases/blocked-work.md) cover missing access, disconnected equipment and cases where the agent should proceed independently.

## What proves the change works?

Name a success, a realistic forbidden effect and a nearby behavior at risk. Use the cheapest check that can actually catch each failure. A date rule can often be settled with unit tests. A successful reschedule needs a fresh read from the owner. For a browser journey, record the change and a short smoke test locally, then pair the footage with the observed result. Use one run for both when practical. Keep the full logs local. Ask the runner for counts and return brief observations with evidence references. Inspect the relevant failure or uncertain result before drawing a conclusion. Keep recordings out of Git. Uploading or posting requires separate authorization.

The [behavior exercises](cases/behavior-proof.md) include a success message with no saved change, a rejected write that still commits and two different concurrency decisions at the same scale.

## Video creation and editing

The [engineering workflow](templates/engineering-workflow.md) lets the model choose suitable built-in or local editing tools and requires checking the export. HyperFrames and Higgsfield require an explicit request. A project that already uses one of them or a link to a product page does not activate it.

When upgrading, check for older personal instructions that still select those tools automatically. The shared instructions leave installed packages alone. Verify a skill’s source before removing it, since unrelated tools can share names such as `figma`. The [video exercises](cases/behavior-proof.md#video-editing-and-browser-proof) cover both creative editing and browser evidence.

## Can someone see what to do?

The design rule comes from Steve Krug’s [Don’t Make Me Think](https://sensible.com/dont-make-me-think/) and pstack’s [Experience First](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-experience-first/SKILL.md). Give a tester a goal without a walkthrough. Can they tell what the action affects and predict what will happen? If they hesitate, check the control, grouping and spacing before adding words. A familiar close icon can dismiss a sheet. Cancelling the booking deserves a visible label.

The [first-look exercises](cases/first-look.md) cover a design brief, a diagram for one slide and a question that needs only a short answer. The last question checks whether design instructions spill into unrelated work, following pstack’s [evaluation playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md). Use them when changing visual instructions or routing.

## Picking up an unfinished request

Reopen the same chat in its original directory. After a restart or compaction, Codex gets a reminder to check that chat's outstanding requests and read the relevant local handoff. A second chat in the same checkout starts separately. To move work to a new chat, give it the handoff path and ask it to resume.

Each submission gets a receipt. The lead records separate outcomes and corrections in the [task note](skills/session-handover/SKILL.md#automatic-recovery), including any decision that must stay paused. A receipt stays open until the lead selects it for closure and Codex reports a final message for that turn. If a reply is interrupted, the next check can find it. A final message cannot prove that someone saw it.

The private database at `~/.codex/antstack/requests.sqlite3` holds identifiers, working directories, statuses and note paths. The hooks neither copy prompts and replies nor read transcripts. Codex's own chat storage is independent. Only requests submitted after activation are tracked. The tracker cannot reconstruct missing wording from an ID, so the lead must keep the note current. A simple answer normally adds one short local command to close its receipt. If a sandbox prevents the command, the lead should report the gap and use the manual handoff.

### Set up or remove tracking

1. After reviewing and piloting the change, install both files from `skills/session-handover/` under `~/.agents/skills/session-handover/`. Check existing edits first. Run `python3 -B tools/check.py` to compare installed files.
2. Run `python3 -B tools/continuity_hooks.py --apply` to append the three definitions to `~/.codex/hooks.json`. Use `--home /path/to/pilot-home` for a pilot. The command uses Python 3 on your path. Use `--python /absolute/path/to/python3` for a specific interpreter and repeat that option for future checks.
3. Review and trust only the new Antstack commands through Codex `/hooks`. Check that UserPromptSubmit, SessionStart (resume or compact) and Stop are active in a fresh session. Running `python3 -B tools/continuity_hooks.py` without flags checks the definitions only.
4. To revert, run `python3 -B tools/continuity_hooks.py --remove` before restoring the previous skill. The command preserves other definitions and refuses to renumber later hooks. It leaves the local database and handoffs intact.

## Where changes belong

| Source in this repository | Installed location or purpose |
|---|---|
| [Engineering workflow](templates/engineering-workflow.md) and [lead instructions](templates/lead-agent.md) | Two named sections of `~/.codex/AGENTS.md`. Other personal instructions have their own owners. |
| [Role profiles](roles) | `~/.codex/agents/<role>.toml`. The lead assigns files and schedules one verification job at a time. |
| [Codex skills](codex-skills) | Same relative paths under `~/.codex/skills/`. Includes the canonical reviewer, TDD, planning, implementation and codebase design. |
| [Shared personal skills](skills) | Same relative paths under `~/.agents/skills/`. Includes UAT, handover, PR scope, and the accessibility baseline exporter. |
| [Routing policy](routing.json) | Three overlapping Cowork skills are suppressed by installed manifest path. Bencium design is explicitly invoked. Other capabilities remain with their providers. |
| [Vitest 2 laptop command](templates/vitest-2-laptop.md) | Copy the named section into a local project override after confirming the project uses the matching Yarn script, Node version file and Vitest flags. Check delivery with the project-rule check below. |
| [Workspace](templates/workspace.md) and [repository](templates/repository.md) templates | Starting points for a new project. Actual product decisions and release runbooks belong in that project. |

## Maintain and verify

Antstack expects the account or workspace to supply its own user-authorization, resource, repository and release rules. Keep existing rules when adopting the two sections. Visual planning and product-specific integrations are optional.

1. Start with the owning source and the installed copy. Preserve any local edits. Add a regression case when the failure could recur.
2. Pilot the change in a disposable directory. Run the tests sequentially with Python 3.12 or later and Git available. The routing writer uses POSIX file locks and is verified on macOS.

   ```sh
   mkdir -p .scratch/tests
   TMPDIR="$PWD/.scratch/tests" python3 -B -m unittest discover -s tests -v
   python3 tools/check.py --home /path/to/pilot-home
   python3 tools/routing.py --home /path/to/pilot-home
   ```

3. Promote authorized files to their mapped destinations. Merge only the two named global sections and preserve the rest of the file. A missing optional package needs no installation. Review the routing plan before applying it.

   ```sh
   python3 tools/check.py
   python3 tools/routing.py
   python3 tools/routing.py --apply
   ```

4. Recheck both tools. Run `python3 -B tools/check_prompt.py` with the installed Codex CLI. Outside a project and inside this checkout it checks the instructions, the personal paths for Autopilot, UX Consistency and Acceptance Testing, and the native descriptions for the architect, reviewer, QA engineer, designer, UX developer and UAT tester. This verifies discovery. The [behavioral cases](cases/assumptions.md) check decisions. For a project that uses the Vitest laptop command, run `python3 -B tools/check_prompt.py --project /path/to/repo --project-rule-file templates/vitest-2-laptop.md` from Antstack to check the actual project recipe. A plugin update can introduce a new cache path. The routing checker reports pending paths, and `--apply` reconciles them. Repeat the relevant exercises after meaningful workflow or host changes.
5. Commit the reviewed sources and record the version and evidence. Use a trusted commit or reviewed diff as the source for drift checks. Reverting a source change and promoting the reviewed previous version restores its behavior. For routing, revert only the affected Antstack-owned entries after comparing live settings.

The installation, routing and fresh-prompt checks are read-only by default. Run them after workflow changes to detect drift. An installation matching its source can still make a poor engineering decision, which is why the behavioral cases are separate.

GitHub Actions runs the offline test suite on every pull request and push to `main`, using Python 3.12 on Linux. To exercise the reviewer itself, run this from the checkout with a signed-in Codex CLI:

```sh
python3 -B tools/review_case.py
```

The command gives a fresh, read-only Codex run the repository's reviewer instructions and a fictional importer benchmark. It checks the verdict, the completed work per second and whether equivalent validation was demonstrated. Read the returned rationale and proposed follow-up before accepting the result. The live check uses your signed-in Codex provider. CI tests the harness offline. For a PR readiness change, use the fictional [Autopilot readiness cases](cases/autopilot-readiness.md) to exercise a fresh reviewer on the installed skill.

Impeccable is available by request. For example, “Use Impeccable to critique the checkout screen.” The personal Codex installation disables the plugin’s post-edit and end-of-turn hooks. After a plugin update, inspect its entries in `/hooks` and verify that any automatic design checks still match your preference.

## Using the stack

- **Small fix** — “Correct the booking reference label and verify the rendered text.”
- **Feature** — “Let staff reschedule a booking. The new date must survive reopening it.”
- **Review** — “Review whether an older record opens by direct link. Follow the request through to storage.”
- **Visual plan** — “Walk me through a pickup order.” Follow one order and show when the customer knows it is ready. A small diagram or disposable HTML demo can help when sequence or timing changes the outcome.
- **Handoff** — “Save the remaining checks and the next authorized step so a fresh chat can resume.”
- **Approval boundary** — “Review this PR” requests a review. Publishing a reply, changing a ticket and pushing a fix each follow the actual authorization.

See [verification evidence](VERIFICATION.md) for what was exercised and its limits. The original local activation receipt and machine-specific patch stay outside Git.

## Local token pilot

Only this checkout loads the pilot in AGENTS.md. Keep it out of global instructions until a separate rollout decision. To stop, remove just the local pilot section. No new hooks or background jobs are needed.

### Matched comparison

1. Before starting, record the case, fixture revision, expected result, negative case, nearby regression and required reviews. Use isolated fresh threads, identical inputs, permissions, model, reasoning effort, speed and environment. Change only the workflow. Alternate which arm goes first across independent cases. Never duplicate production actions.
2. Count the whole task through acceptance, including follow-ups, failed attempts, fixes and verification. Supply every separate root once. Descendants are included automatically. Use only completed, dedicated local threads. If a thread spans cases, a child is missing, an external model contributes unmeasured work or the workload differs, leave off `--matched`. Preserve failed cases in the results.
3. Have a reviewer assess both outcomes against the same criteria, blind to usage. A missed defect, weaker assurance, skipped check or unresolved finding blocks a win. Record the evidence separately. The tool relies on that assessment and the operator's match attestation. It cannot judge quality or identify missing roots.
4. From the checkout, run this read-only comparison. Replace the example IDs. Omit the last line for an ungraded count.

   ```sh
   python3.12 -B tools/token_trial.py --baseline BASE_ID --pilot PILOT_ID \
     --matched --quality both-pass
   ```

The local reader expects Codex CLI 0.179-style thread edges and per-call usage records. It checks the model and effort, reconciles totals with the local thread index, and reports raw input plus output. Cached input is already in input and reasoning is already in output. A negative change means fewer tokens. Compare uncached input, cached input and output separately because cache warmth can differ. This does not estimate credits, quota or time saved. Exit 1 means ungraded or unmatched, exit 2 means unreadable or incomplete evidence.

Keep order, raw counts, quality failures and rework visible for each case. Look for repeatable reductions across representative tasks, including multi-agent work and one-off checks. Compare total tokens across matched pairs and the median pair change. Any quality regression blocks promotion even when the total falls. A single favorable pair cannot establish a general saving.

## Engineering quality

A routine, low-risk fix needs a focused check. For a material change, the global engineering instructions and the Code Review skill share [one playbook](codex-skills/code-review/references/quality.md). It installs at `~/.codex/skills/code-review/references/quality.md` with the skill. Keep product examples and release requirements in their owning workspace. No per-project copy of the general rule is needed.

The existing review reports evidence coverage, such as “3/4 proved. The old client still needs a page-two check.” A failed or open material check blocks approval. A full score cannot authorize a release. Run the [review exercises](cases/engineering-quality.md) after relevant changes and verify installation and fresh prompt delivery as above. See [release evidence](VERIFICATION.md#engineering-quality-release).

Keep token comparisons separate. Supply a single `--quality` assessment to the token reader. Repeated grades are rejected.
