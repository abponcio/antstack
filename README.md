# Personal Codex engineering workflow

Describe the behavior you need and open Codex in the owning checkout. The lead handles small tasks directly. On a substantial change it selects specialists, assigns files, schedules verification and returns one result. You own material business, design, cost and architecture decisions. When Codex asks a question, the task and its delegates pause.

| What to do | Example |
| --- | --- |
| Start a small fix | “Correct the booking reference label and verify it.” |
| Start a feature | “Let dispatch reschedule a test booking. The new date must still be there when I reopen it.” |
| Save unfinished work | “Save a handoff for booking rescheduling.” |
| Resume in a new chat | “Resume booking rescheduling from this workspace’s handoff and verify the current checkout.” |
| Close the work | “Finish the agreed checks and close the handoff.” |
| Improve a recurring problem | “Review these two examples and propose where the rule belongs.” A lasting change requires approval. |

## Files and ownership

| Location in this project | Active location or use |
| --- | --- |
| `roles/*.toml` | Nine personal profiles copied to `~/.codex/agents/`. The filename matches the native role name. |
| `skills/<name>/SKILL.md` | Three personal skills copied to `~/.agents/skills/<name>/SKILL.md`. |
| `templates/lead-agent.md` | The Lead engineering agent section of `~/.codex/AGENTS.md`. The laptop rule also permits explicitly assigned specialist edits. |
| `templates/workspace.md`, `templates/repository.md` | Starting points for a new organization or repo. Merge only verified, relevant guidance. Existing product and design guides stay with their owners. |
| `VERIFICATION.md` | What the installation actually demonstrated, including client differences and remaining limits. |

## Choosing the work

| Work | Start with | Evidence to close |
| --- | --- | --- |
| Feature or cross-repository change | Existing stage skills, Efficient Task Slicer and the relevant product registry. Architect traces contracts. Software Engineer owns named files. | Each affected caller works through its entry point. Each release has a verified dependency order. |
| Discovery or architecture | Researcher checks current sources. Architect records material choices with the relevant project. | Source-backed answer or approved decision and a way to verify it. |
| Bug, review or functional QA | Existing debugging skill, canonical code review and QA Engineer. Lead schedules the checks. | Reproduction, fix and focused regression evidence, plus relevant final suite results. |
| UI discovery, design system or UX consistency | UI/UX Designer uses the owning design guide and ux-consistency. UX Developer implements the agreed scope. | Independently inspected rendered states, responsive layout, keyboard and pointer behavior. |
| Business acceptance | Independent UAT Tester uses acceptance-testing on an authorized target. | PASS, FAIL or BLOCKED per criterion. The same failed journey is exercised after repair. Required human sign-off is tracked separately. |
| Migration, infrastructure or incident | Architect or DevOps Engineer uses the owning repository runbook and existing incident or deploy skills. Check old and new callers, data validation, rollout order and recovery. | Scope-specific checks and actual authorization for any external mutation. |
| Release | Current project release runbook or deployment checklist. | Authorized target and version, observed outcome and recovery path. |
| Handover or process improvement | session-handover and the current questions/authorization rules. | Verified resume state, or a specific improvement approved for its owning scope. |

## Installing on another local account

1. Inspect that account’s existing personal instructions, role names and skill directories. Preserve its local policies and approvals. Use project-scoped `.codex/agents/` and `.agents/skills/` for the pilot.
2. Parse the role files as TOML and run Codex’s skill validator on each skill folder. Use a fresh session in the pilot to check what the installed client actually discovers. A named child returning an observation from its private instructions distinguishes native dispatch from a generic role assignment.
3. After approval, copy each reviewed TOML and skill to the personal locations above. Resolve existing destinations individually. Merge the lead section and the agreed file-ownership rule into the personal AGENTS.md. Keep the prior text or a reversible patch for that account.
4. Start a fresh session outside the pilot. Check instruction inheritance, role and skill discovery, and a realistic handoff or acceptance journey. The activation patch in this project is specific to the original machine.

## Maintenance and rollback

The source files here and the installed files are separate copies. Edit the source, pilot the affected behavior, compare with the installed copy, and apply the reviewed change. A locally modified destination needs a merge. A new chat picks up the new instructions. Verify discovery from a checkout outside this workflow project. If the client trims its skill list, the global lead instructions give the on-disk location.

For local agent selection, use a named profile when the client exposes one. If it offers only generic delegation, assign the corresponding installed TOML brief explicitly. A child uses the parent's permissions. Exclusive file assignments and independent review are working agreements. The lead schedules heavy checks under the existing laptop limits.

For rollback, compare installed role and skill files with their maintained sources or the activation receipt. Remove only the copies that this installation owns, preserving intervening edits. Revert the two specific changes to the personal instructions using the recorded patch. Review its reverse application against the current file first. Other Codex settings have independent owners.

[Subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Skill discovery](https://learn.chatgpt.com/docs/build-skills)
