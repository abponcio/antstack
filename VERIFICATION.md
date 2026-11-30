# Local verification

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
