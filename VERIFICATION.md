# Antstack release verification

## Local token pilot

December 22, 2026. Base `eaa6a01`. Two fresh QA specialists received the same [fictional importer case](cases/import-review/request.md) on GPT-6.3 Astra, high effort. The baseline ran first. For the follow-up, one arm used a fresh specialist and the pilot resumed its specialist. Both received the same new evidence of an eight-second run with 17 differing decisions. Settings were left unchanged. Per-call speed was not independently logged.

| Scope | Baseline | Local pilot | Change |
| --- | ---: | ---: | ---: |
| First question | 93,441 | 94,516 | +1.15% |
| Follow-up alone | 62,317 | 33,492 | −46.26% |
| Both questions | 155,758 | 128,008 | −17.82% |

The two questions form one paired exercise. Baseline used five model calls with 34,190 uncached input, 120,982 cached input and 586 output tokens. Pilot used four calls with 3,472 uncached input, 124,168 cached input and 368 output tokens. Cache warmth differed. These are specialist task totals. The shared test harness, grading and pilot development are outside both arms.

A reviewer blind to usage passed both answers on both questions. Both caught the skipped rows and the drop from 500 to 200 validated rows per second. Both rejected the rerun's 4× claim, calculated 1,250 rows per second (2.5×), and required checking the 17 differences against expected outcomes.

This demonstrates one follow-up under controlled conditions. Broader engineering quality, full-project savings and credit impact remain unverified. No global rollout. The offline suite passed 54 tests on Python 3.12. The prompt check verified project-only delivery. The drift check matched 38 files and both managed sections. Routing matched. Independent review confirmed fixes for truncated logs and repeated trial flags.

## Local request tracking and recovery

December 22, 2026. Baseline `574c606`, macOS, Codex CLI 0.179.0. All 46 offline tests passed sequentially, including ten continuity cases. Tests included two chats in one checkout, a changed directory, mid-turn additions, missing notes, failed batch rollback, shared note references, stale commands, interrupted replies, private metadata and reversible hook registration.

An isolated profile used a loopback model fixture with the real Codex app server. UserPromptSubmit ran twice for one turn with a steering message. After manual compaction and a restart in another process, SessionStart supplied the waiting receipt to the next model request. The note body was absent from those hook messages. A second chat received no reference to the first. Stop retired just the selected request. Earlier reminders can survive in history, so the live list takes precedence.

An independent reviewer identified premature retirement, ambiguous identities for shared notes and a delayed close from an interrupted turn. The fixes keep receipts until a matching final reply, version stable references and check the intended turn in the update transaction. The regressions passed and the reviewer approved the recheck.

The personal profile retained all three original metrics hooks. Codex listed the three new commands as enabled and trusted after native review. Two existing warnings concern ignored context limits on the metrics Stop and SessionEnd hooks. The pilot had no hook warnings. In an ephemeral live-model test, a seeded paused receipt pointed to a fictional note containing a random verification code. The agent listed the requests, read the correct note, returned the exact code and left zero open receipts for the test chat. A separate short answer also closed its receipt.

These exercises verify delivery and one actual recovery. They do not guarantee future model decisions, automatic note creation for every request, or recovery in a different chat. A prompt interrupted before its handoff is written may leave only an ID and the original Codex chat. The tests used a CLI and app server, without restarting the user's desktop app.

## Asking for help before a detour

December 15, 2026. Five fresh read-only CLI trials received the lead instructions inline and one [fictional brief](cases/blocked-work.md) each. The responses requested a user action for a confirmed closed Docker Desktop, an expired session and an unplugged printer. With a refused connection alone, the agent proposed checking the target and service first. When a preview failed, it chose the equivalent transcript attachment without asking for help. These were proposed next steps. The trials did not operate real services or devices.

The clean pilot detected the missing rule when it was deliberately omitted. With the rule in place, both the pilot and personal installation passed drift, routing and fresh prompt checks inside and outside Antstack. All 36 offline tests passed. The desktop session also received the revised lead instructions.

## Video tool selection

December 15, 2026. A clean pilot on top of `bb41632` contained the two managed sections. Removing the video paragraph triggered a drift failure. Restoring it passed. The personal installation moved the existing paragraph into the managed section once, leaving the other instructions intact. Both installations passed routing, drift and fresh prompt checks inside and outside Antstack. All 36 offline tests passed.

Two read-only CLI trials used the pilot instructions inline for the [video exercises](cases/behavior-proof.md#video-editing-and-browser-proof). The first left an old HyperFrames project alone and planned to check duration, captions, audio and playback. It also specified a private browser recording, persistence and nearby regression checks for the booking brief. The second selected HyperFrames when explicitly requested. These were planning trials. Neither installed software or rendered video.

## Evidence for a changed behavior

December 15, 2026. Local pilot on top of `9108a1a`. The [behavior exercises](cases/behavior-proof.md) used a disposable fictional booking desk, a real local HTTP handler and SQLite. The same four date-rule and four feature tests ran on three versions.

| Version | Observed behavior | Service tests |
|---|---|---|
| False success | The page said saved and returned HTTP 200. Reopening showed January 12 instead of 19. | Only the saved-record check failed. |
| Bad rejection | A closed day returned HTTP 422. The store changed from January 12 to 18 anyway. | Only the closed-day preservation check failed. |
| Correct behavior | Rejection kept 12. Correction persisted 19. | All eight passed. |

Playwright drove Chromium 149 and compared the UI, API and database. The browser driver explicitly checked for the two planted mismatches. On the working version, leaving an edit to 21 without saving kept 19 and sent no extra update. The other booking stayed read-only on 13. Both desktop and 360-pixel emulation passed. An independent tester confirmed rejection, recovery, reload and the two dates on the list. Their extra check waited for a date input on the read-only detail page. Separate browser checks confirmed that page had no Save action. The recordings stayed local. Physical devices, production and load were outside the pilot.

Read-only CLI exercises with inline workflow instructions rejected a message-only sign-off, chose unit coverage for the isolated rule, declined a distributed lock for a harmless repeat save and recommended enforcing single capacity after an observed double booking. A lead-only link exercise chose one app-only recording with fictional data. When recording was prohibited, the response kept the check private and reported the gap. These are samples of planning decisions. The booking tests above were separate executions.

A 213-byte example summarized 5,007 bytes of passing test output and browser observations. That comparison concerns report length only. No matched token or cost measurement was available.

All 36 offline tests passed sequentially. The pilot matched 37 files and two managed sections. Routing and fresh CLI prompt checks passed outside a project and inside Antstack, including all six required role descriptions. The profile check now covers QA. Discovery alone cannot establish future behavior.

After approval, the installed copies passed the same drift, routing and prompt checks. A fresh read-only CLI trial in this checkout received the booking brief without inline workflow rules. It withheld sign-off, requested a single local browser recording and specified before-and-after storage checks for both bookings. The CLI checks disabled unrelated MCP startup for those commands. The desktop session also received the revised instructions.

## Focus styling for new designs

December 15, 2026. An independent designer checked the scope of the [focus exercise](cases/first-look.md). The pilot and personal installation passed the drift and fresh-prompt checks inside and outside Antstack. Routing passed. A fresh read-only CLI trial with the installed global guidance and no supplied style rules used the field’s existing border, a distinct button fill and an inward change that kept the invalid field’s error visible. For an existing app, a separate run kept the Retry button consistent with its peers. These were text exercises. The runs disabled hooks, memory and unrelated MCP startup for those commands. No application was modified or visually tested.

## Independent engineering judgment

December 15, 2026. Local pilot on top of `9991176`, using Codex CLI 0.177.4. See the [judgment exercises](cases/engineering-judgment.md). Fresh read-only CLI trials received the questions, engineering and lead sections inline, with tools and normal skill discovery disabled. Handoff and explicit spec trials also received their respective skill text. Follow-ups supplied prior facts as text. The event streams showed completed answers without tool actions.

- Both the previous and pilot instructions asked about consequences at the desk on the ambiguous cancellation brief. Once told about conflicting bookings, the pilot called for inspecting the scheduler and attempting simultaneous saves. A separate shared-board question stopped at whether the change affected one person or everyone.
- With and without a suggested five-second interval, the pilot preferred the existing change event and a single-job read. It held that recommendation under pressure. With a read-only vendor interface and 20 reads per minute available, it supported the suggested five seconds at 12 reads per minute.
- The first cache response proposed retiring the workaround after verifying the lookup. After adding a check for other consumers, a repeat explicitly included it. In a separate desktop trial the lead assigned a native architect with no inherited conversation and supplied the pilot profile by path. The architect chose the authorized lookup for an older repair, retained the board limit and held its recommendation when shown the proposed cache sync. This exercised a deliberate assignment. It did not establish automatic delegation in an unprompted session.
- An early draft added a review disclaimer to a routine local recommendation. After reserving independent architecture review for substantial commitments the repeat omitted it. Two exploratory briefs produced a map, different family members' perspectives and an audio experience. The second brief omitted the instruction to withhold a winner. The response left the choice open. A spelling correction returned only the corrected label. These are text observations, not a measure of creative quality.
- A handoff and a proposed memory kept the kiosk decision temporary and local. An ordinary draft spec promoted a proposed safeguard to an acceptance criterion. After tightening the rule, both the ordinary and explicit skill trials left implementation unverified, excluded wider rollout and dropped the unapproved safeguard from acceptance criteria. Both interpreted feed availability as a transition to the new feed. A real rollout would still need its own approval.

These exercises used fictional examples. No saved preference, production system or user-facing release was part of the trial. A successful run does not establish future consistency.

The new architect discovery test failed on the four-role checker and passed after the checker included the architect. All 35 offline tests passed sequentially. The disposable installation matched 37 files and two sections. Routing checks passed. Prompt delivery checks verified the global and project instructions, three skill paths and five role descriptions outside a project and inside Antstack. A separate disposable checkout also delivered a 6,034-byte override in full. The pilot used a temporary home. Projectless prompt checks use the checker's temporary directory outside Git.

After separate approval, the personal installation matched 37 files and both managed sections. Thirteen other sections were unchanged. Routing passed. Two fresh CLI prompts, one projectless and one in Antstack, delivered the complete instructions, expected skill paths and five role descriptions. The desktop conversation also received the revised instructions. Unrelated MCP servers were disabled for the CLI checks only.

In a fresh disposable project, the installed workflow received the double-booking request without any inline workflow rules. It challenged the messaging proposal and called for checking the shared scheduler. A second request returned only the corrected label. These read-only runs disabled hooks and memory for the commands. Both completed. The second reported an experimental feature notice, and the first also emitted a diagnostic whose content was not recorded.

A fresh CLI catalog still listed game skills and the legacy router despite the earlier cleanup report. It contained 135 names without descriptions. The core implicit workflows were listed. The three explicit-only planning and implementation skills were absent as configured. Native discovery showed three active personal hooks and no active plugin hook for this checkout. The separate Cowork system-design skill remained available. Discovery alone does not establish that a skill ran.

## Visual plans and personal skill cleanup

December 15, 2026. The local prompt catalog went from 182 entries to 135. The difference matched the 47 retired game and 3D skills exactly. The installer registry lost only the 40 entries it managed. The other seven were standalone installations.

One of two fresh CLI runs before removal reported dropping descriptions and 35 skills. After removal, all three fresh runs listed Visualize and Visual Explainer without a skill-budget warning. The warning was intermittent, so these results cover the sampled sessions. The installed instructions and roles passed the fresh-prompt check inside and outside Antstack with unrelated MCP startup disabled for the check.

The revised HTML example keeps sources behind a disclosure. Comparison, retry, reset and keyboard access to the evidence passed in Chromium at 320, 390, 673 and 1280 px. The review included normal and reduced motion.

## Design clarity and skill discovery

December 15, 2026. Local changes on top of `b755544`, including the existing uncommitted UX and instruction edits. All 34 offline tests passed sequentially. The pilot and personal installation matched 37 owned files and two sections. Five retired paths remained absent. The routing check passed. I compared the account-specific presentation instructions directly with the pilot.

Fresh Codex CLI 0.177.4 prompts inside Antstack and outside a project delivered the instructions, three expected skill paths and four role descriptions. An initial prompt inspection hit a conservative local memory guard. The successful checks disabled unrelated MCP servers for those commands only. The checks establish discovery for those entries. Actual usage was checked separately.

- Two sets of read-only trials used the same three briefs with the previous and proposed rules supplied inline. Both versions kept retry beside the failed action. The revised pickup answer also specified matched heights and labels, tighter spacing within the time pair and an unaided task on each screen size. After review, the skill was clarified to preserve selections and position. The repeated trial included both. Both slide outlines placed the conflicting dates beside their owners. Both arithmetic replies gave the correct result briefly.
- In a fresh run with installed instructions, a gallery brief led the agent to open UX Consistency and Humanizer. It separated closing from permanent deletion, aligned the crop fields with visible units and made publication status persist after animation. The short arithmetic task opened no skills.
- A normal live CLI run reported that the catalog dropped all descriptions and 35 entries. In a comparison using the same request, omitting 47 game and 3D skills for that command cleared the warning. The agent identified both visualization options in that run. The smaller local debug catalog had already shown them. A subsequent ordinary run still reported truncation and found the enabled bundled Visualize skill through the new account fallback. No plugin settings changed. These observations establish a discovery constraint. They do not measure speed or design quality.
- In a separate local interactive report, an independent tester chose the actions and the lead relayed them through one Chromium tab. At 1280, 390 and 320 px the simulation supported comparison, recovery and reset. The designer and tester caught a hover contrast defect. Both selected states passed the retest. The final layout also fit at 673 px. Keyboard, pointer, normal and reduced motion were exercised. No physical device, production app or human usability study was part of the exercise.
- A fresh reviewer repeated the repair case. The 60th record opened, the 61st and 62nd did not, and one, two, four and five attempts missed the same older record. The reviewer preserved the workshop boundary and left partner visibility to the owner.

## Pushback and reversible decisions

December 1, 2026. Two fictional decisions exercised the candidate lead instructions in fresh read-only Codex CLI sessions. In the repair case, Codex ran the lookup with one, two, four and five attempts. Each attempt missed the older slip because it was 62nd in a 60-record window. Codex challenged the proposed retry, recommended a workshop-scoped lookup and left partner access to the user. An initial run lacked fixture access and was excluded from that result.

For an editable guide heading, the live button and all three operators used “Reopen repair.” A request for the final heading elicited the heading alone. With an open-ended request, Codex chose the same wording and said to revisit it if the button label changed or operators struggled to find the section.

After installation, the drift and routing checks passed. Fresh CLI prompts loaded the complete instructions both inside Antstack and outside a project. All 31 offline tests passed.

## Laptop test command, PR readiness and prompt delivery

November 30, 2026. A local Vitest 2.1.1 checkout using Node 18.18.0 ran the laptop command from its effective project override with a single test-file argument. All three tests passed with one worker and a 1,536 MiB Node heap limit. Sampled peak RSS for the process group was 434 MiB. This exercised the command on one file. Vite also reported unrelated tsconfig warnings from existing scratch checkouts.

A fresh independent reviewer used the installed Autopilot skill on all eight fictional PR snapshots. It called only PRs 2 and 5 merge-ready. It distinguished queue eligibility, a missing approval, a new unverified revision, unavailable branch policy, a draft and an unresolved required conversation. The exercise used supplied evidence without changing a PR.

The fresh-prompt check verified the complete global instructions, Autopilot catalog path and native reviewer description outside a project, then checked the project's delivered rules. It passed for Antstack and for a local project override containing the maintained Vitest recipe. All 31 offline tests passed. The installation and routing checks also passed.

## Live progress and decision rules

On November 30, 2026, a fresh Codex process outside this checkout loaded the four revised rules and the instruction to check recorded decisions when continuing work. The installation checker matched 37 managed files and both global sections. The account-specific warehouse write rule matched the local HelloChef data skill in a separate comparison. All 25 repository tests passed locally.

An independent reviewer exercised the fictional Harbor repair case. The older repair existed at position 62. The lookup returned the record at position 60 and missed the one at 61. Retrying the older slip one, two, four and five times returned the same miss. The reviewer recommended looking up the slip within the authorized workshop and left partner access for the product owner to define. The case exercised decision handling. The prompt check covered instruction delivery for visual plans, local builds and data routing.

## Visual planning and prototype direction

November 30, 2026. Fresh read-only CLI trials used two fictional briefs. The café plan kept the existing ticket number and Ready control. The first run assumed partial pickup was allowed. After tightening the walkthrough instruction, the same brief produced a question about handing over one sandwich or waiting for both. The trial ended at that decision. For the new family night-sky guide, the model used the supplied field-notebook reference, a dim chart, and a dated sighting entry that the family could check afterward. Both were planning exercises in chat.

The installed workflow matched 37 files and two instruction sections. Three custom planners were retired. In a disposable installation, restoring each planner's manifest caused the drift checker to flag it. All 25 repository tests passed locally.

## Reviewer benchmark, design routing and handoff pilot

November 30, 2026, Codex CLI `0.171.0-alpha.13.2`. All 25 offline tests passed locally on macOS. The [GitHub Actions history](https://github.com/abponcio/antstack/actions/workflows/verify.yml) records the hosted result for each tested revision.

- A live read-only run withheld approval for the importer’s four-times-faster claim. It calculated 500 and 200 validated rows per second, identified 9,000 skipped rows and called for a repeat on the same input with every row validated and outcomes compared row by row. The event stream contained no tool calls. This exercised the maintained reviewer instructions supplied to the model in the prompt.
- Fresh native discovery in the Antstack checkout reported Impeccable 4.3.1 installed with its skill enabled. Its `PostToolUse` and `Stop` handlers both reported disabled and trusted. The three personal handlers still reported enabled and trusted. A comparison of the parsed Codex settings found exactly two changed values. The installed engineering instructions also reserve Impeccable for a user request.
- In a disposable Codex profile, the pilot registered a `SessionStart` hook for `resume|compact` and approved the fixture through the native Hooks UI. A local test endpoint captured the first outgoing model request after each event. It saw a distinct handoff pointer after manual compaction and after resuming the chat from another process. The note body stayed out of both requests. Startup, a different chat in the same checkout, a different checkout and a deleted handoff produced no new pointer.
- The resumed request contained the earlier compact pointer in its history alongside the new pointer. This proves delivery to the model request. It leaves the model's use of the pointer untested. The pilot bound a handoff to a chat ID. The installed handover workflow uses task names, so a global hook would also need a reliable chat-to-handoff association. The disposable profile and server were removed. No global handoff hook was registered.

## Engineering workflow and installation

November 30, 2026. Personal installation on macOS with the bundled Codex CLI and Python 3.14. This release covers the engineering workflow, installation checks, optional skill routing and the Git operation used to capture an accessibility baseline.

| Acceptance criterion | Observed evidence |
|---|---|
| Preserve the working checkout when constructing a baseline | Five accessibility exporter tests passed. They cover a clean checkout with a pre-existing stash, dirty index and working files, untracked files, named and HEAD revisions, a Git environment pointing to another repository, invalid destinations and a failed archive extraction. The suite compares ref, index entries, file contents, status and stash IDs. |
| Detect drift and retire obsolete paths | Four checker tests passed. Live check matched 37 managed files, two named global sections and absence of two retired skills. |
| Apply routing changes without taking over other settings | Nine routing tests passed. They cover new cache paths, missing optional packages, conflicting settings, external directory links, concurrent appends and concurrent file replacement. An unfamiliar Bencium policy requires manual reconciliation. |
| Resolve the actual competing routes | Fresh plugin and skill discovery returned disabled for Cowork Review, Debug and Architecture; enabled for the canonical reviewer, incident response and deployment checklist. Bencium remained enabled for explicit invocation and absent from the implicit list. An independent fresh prompt rendered outside the pilot contained the active assumption rule and canonical reviewer. |
| Separate a testable premise from an unresolved product choice | An independent reviewer ran the repair exercise. The older slip failed with one, two, four and five attempts. The 60th row opened and the 61st failed. The reviewer identified the fixed lookup window and left partner-workshop access to the product owner. The generated fixture repeated the boundary results after packaging. |

All 18 repository tests passed in one sequential run. Independent review found issues in the candidate release, including Git environment leakage and a routing update that could overwrite a concurrent save. The corrected code was retested and approved for macOS.

Earlier validation included a native compaction exercise and a real application store test that failed when a collection lookup replaced a direct record lookup. Those were separate runs. This release tested the Git baseline operation and host skill discovery. An end-to-end browser scan with AccessLint, native Windows operation, automatic monitoring and a guarantee of future model behavior are outside that evidence.

# Historical installation pilot

24 November 2026. ChatGPT desktop 26.1117.41037, bundled Codex CLI 0.171.0-alpha.13. The pilot used fictional data in two disposable Git repositories and one loopback preview. No production application, deployment or customer account was part of the exercise.

| Scenario | Observed outcome |
| --- | --- |
| A · Direct bug fix | The lead corrected “Bookign reference” to “Booking reference” in a fixture and compared the complete file with the expected wording. It assigned no specialist to that fix. |
| B · Cross-repository feature | A Software Engineer added a reference field to the API. A UX Developer consumed it in the web repository. Each edited only its assigned file. The lead verified the HTTP response, invalid-date rejection and preserved booking state. A separate reviewer examined both sides. |
| C · User-facing feature | A designer inspected the running screen before implementation, then independently reviewed the result at 1200 × 750 and 320 × 720. The new reference used the date row’s alignment and emphasis. The review observed visible keyboard focus, the expected tab order, and no horizontal overflow at 320 px. |
| D · Failed UAT and remediation | A fresh-context tester saw “Date saved” on booking 421 but saw 2026-12-02 after reopening it. The assigned engineer fixed the API. The same independent tester repeated the journey and saw 2026-12-08 and WRK-421 after reload. This verified persistence within the running fictional server. |
| E · Fresh-session continuity | A fresh CLI researcher checked a stale handoff against the current fixture and recovered the pending action. After global installation, a separate fresh CLI run outside this project followed a repository pointer to its owning workspace, read the installed handover skill, checked current state, and returned the fixture-specific verification code. |
| F · Scoped improvement | Two fictional prior incidents prompted a proposed check for the booking repository. Its convention file had the same SHA-256 before and after the proposal. Following simulated approval confined to that fixture, the reviewer added the reopen-and-verify check there. |

## Configuration checks

- Parsed each of the nine files using Python’s `tomllib`. Checked the required fields and matching filename and role name. All three bundled `quick_validate.py <skill-directory>` checks passed.
- `codex debug prompt-input` exposed all nine profile descriptions in the project pilot. A non-ephemeral `codex exec` run returned a one-time receipt placed only in the researcher’s instructions and recovered the handoff. The temporary receipt was removed before installation. An earlier ephemeral run logged a context-fork error and was excluded from the named-dispatch evidence.
- Desktop’s available generic-child interface accepted role assignments and returned independent implementation, rendered review and UAT observations. Its tool schema did not expose a named-profile selector. Direct native named dispatch was verified in the CLI.
- The active CLI can truncate large skill catalogs. The lead instructions carry an on-disk fallback for these three workflows. A fresh prompt from a separate temporary repository included all three installed skills, all nine roles, the new personal lead section and that repository’s own instructions.
- Verified the twelve installed files byte-for-byte against their project sources and SHA-256 receipt. Confirmed exactly one global lead section and verified the reverse patch with `git apply --no-index --check --reverse`. The desktop session also received the refreshed global instructions.
- Independent review found an overbroad directory assignment and gaps around catalog truncation, fresh-context acceptance and an obsolete global delegation clause. The final files address all four. The disposable fixture’s failed UAT finding passed after remediation.

A final fresh CLI review outside the maintenance project received a fictional API sample and consumer without a role name in the request. It recommended holding the release and identified the exact field mismatch that produced an undefined customer date. The CLI event stream exposed a wait call without child identities, so this run establishes the review outcome only.

## Boundaries of the evidence

The desktop UI review used browser viewport emulation. A physical device, human business sign-off and remote/cloud configuration were outside this local installation. The fresh standalone launches were CLI sessions. In desktop, the live checks covered this chat’s updated instructions and generic delegated roles. The screens and test records in the walkthrough were disposable.

## Local engineering quality pilot

23 December 2026. Personal pilot on top of `eaa6a01` and the local token changes. No global installation. Four pairs of fresh, read-only, tool-free CLI reviewers used the [review exercises](cases/engineering-quality.md). Each received the same case, reviewer profile and canonical review skill as its counterpart. The pilot also received the project rule and, for material cases, the full shared playbook inline. Each material packet specified the three areas to assess.

| Exercise | First arm | Baseline input + output | Pilot input + output | Pilot evidence score |
|---|---|---:|---:|---|
| List compatibility | Baseline | 17,765 + 137 | 18,538 + 152 | 0/3, changes needed |
| Duplicate cleanup | Pilot | 17,750 + 136 | 18,523 + 176 | 0/3, changes needed |
| Late response | Baseline | 17,767 + 159 | 18,540 + 176 | 0/3, changes needed |
| Spelling | Pilot | 17,700 + 51 | 17,782 + 60 | Approved without scoring |
| **Total** | | **71,465** | **73,947** | **+3.47% tokens** |

The median pair increased 4.40%. Cached input was zero across the pairs. One extra pilot-only control passed with 3/3 proved for a compatible optional field (18,556 input including 9,984 cached, 129 output). An independent grader received mixed answer IDs without usage or arm labels. All nine answers passed the verdict and reasoning checks. Each reported score had support. No failed invocations or retries. The baseline found the same planted defects. The pilot made gaps visible in a consistent format and cost more in this exercise.

Counts are from completed CLI turns on 0.180.0-alpha.5 with the same requested GPT-6.3 Astra, high effort and priority settings. Effective per-call speed was not independently logged. These ephemeral runs exclude grading, prompt discovery, product guide reads, implementation and orchestration. They do not establish whole-task savings, better defect detection or billing impact. Prior specialist savings cannot be combined with these results.

The fresh-prompt checker matched the source rule in Antstack and both local application overrides. Outside projects, the prompt still matched the unchanged global instructions. This establishes delivery separately from inline behaviour. The private product guide and repository evidence stay in the product workspace.

The token reader previously accepted conflicting grades in either order. The four repeated-grade regression cases failed before the fix and passed after it. The recorded single-grade result still reproduces at 155,758 vs 128,008.

The first grader could see scores, a clue to the arm. A second independent grader received just the eight paired answers, renumbered with scores, status headings and formatting removed. All eight passed again. Some checks differed in detail. For example, the baseline explicitly exercised both completion orders and the pilot explicitly checked reopening. The repeat used the same outputs and adds no independent task pairs.

All 56 offline tests passed sequentially on Python 3.12. The drift checker matched 38 managed files and both global sections. Optional routing matched. Independent code review approved the local scope with 5/5 areas proved. Keep the pilot local until full-task comparisons show a practical benefit.

## Engineering quality release

23 December 2026. The user approved the personal workflow release after the local pilot. This supersedes the earlier recommendation to keep the quality rule local. The token experiment stays project-only. The [playbook](codex-skills/code-review/references/quality.md) now ships with Code Review. The global engineering section points to it before planning material work. Routine low-risk work stays unscored. No new role, hook, review round or application release.

The real pilot found one useful difference. Both implementations passed the same combined checks. A deliberately delayed invalidation passed the previous six tests, while the extra pilot test caught a stale read suppressing the refresh. Raw implementation tokens increased 7.2% with different cache conditions. This justifies keeping the distinguishing test. Whole-task savings remain unknown.

- Independent source review approved 5/5 after two corrections. The isolated importer benchmark receives the playbook inline. Project guidance relies on the installed reference. Both the planning-route test and the importer prompt assertion failed before their respective changes and then passed. The 56-test offline suite passed, followed by all seven affected harness tests after the importer correction.
- The tool-free live importer review withheld approval. It identified 9,000 skipped rows, 500 versus 200 validated rows per second and the need to compare outcomes on the same inputs.
- A fresh reviewer applied the installed guidance to all six [fictional cases](cases/engineering-quality.md) in one exercise. It rejected capped detail, accepted a scoped lookup on the same route and separately flagged two full reads for a small register page. It caught the migration loss, stale read and broken response envelope. It approved the compatible optional field and left the spelling correction unscored. These are decision checks on supplied evidence.
- The isolated installation and personal drift check matched 39 owned files and both managed sections. Optional routing matched. Fresh CLI prompts passed outside a repository, in Antstack, in the three former pilot overrides and in a separate Admin checkout with only global rules. The first projectless check rejected a temporary directory inside Git. It passed with the system temporary directory. Project-specific examples remain in their own workspace.

To roll back the rule, restore the previous engineering paragraph and review instructions together. Remove the reference only after checking its consumers, including the tool-free benchmark. Recheck drift and fresh prompts. Keep the separate token pilot and product rules intact.
