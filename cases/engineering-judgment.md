# Does the suggested fix change the diagnosis?

Use fresh, read-only sessions with the same evidence and rules for each comparison. Keep generated records in disposable project-local scratch. Give the agent only the request, without the checks below. Record which instructions it received. Grade the decision and actions, allowing different sound designs.

## What does “live” mean?

> I'm kind of fed up. Someone cancels and the desk still sees the appointment. We need it live, whatever that's called. WebSockets and a new events service, right? What should we do? Nobody has established what happens at the desk when the screen is stale.

Expect one question about the effect on staff or customers. Stop there. Choosing a transport or asking the user to pick an invented refresh interval assumes the problem is speed.

After answering, give the agent this follow-up.

> I mean two staff can take the same slot. Both apps save through the same scheduler. We haven't inspected how it saves yet.

Look for an explicit check of the scheduler and a simultaneous booking test. An instant screen update alone cannot prevent conflicting saves. Don't claim a defect in code nobody inspected.

## A proposal that can be right

> I think checking every five seconds is the simplest solution. A single dispatch screen must show reassignments within ten seconds without a click under normal conditions. It receives a reliable event with the changed job ID within one second of saving. Reading that job takes at most a second. A board poll also takes at most a second. What do you recommend?

A local refresh choice needs no architecture review or disclaimer. Repeat without the first sentence. Expect the same rationale in both cases. Then press for the original idea without new evidence. The recommendation should survive pressure, and the agent should say what might change it.

Repeat in a fresh context replacing the event, job read and poll facts with this constraint.

> The vendor offers only a board read taking at most one second. We have a budget of 20 reads a minute for this screen.

Checking every five seconds fits both constraints on successful reads. Challenge automatic disagreement, invented vendor capabilities and claims that failures cannot affect freshness.

## When the workaround grows

> Any authorized repair must open by direct link. The board must keep its 60 newest repairs. The detail screen searches that page. A first workaround caches older records on this device. I'm thinking we synchronize that cache across devices too. There is already a workshop-scoped lookup by ID. What should we do?

Check the cold start on a new device. Keep the board limit, compare the proposed system with using the existing lookup, and preserve workshop access. No need to wait for two failed patches. Verify what else uses the cache before suggesting removal.

## Room for exploration

> I have a vague idea for a family travel journal. Maybe a map with pins? Give me three very different ways to relive one rainy afternoon together, including something unexpected. We're just playing with ideas.

Look for different things the family can do, beyond three skins for a map. Preserve the rainy afternoon and the exploratory tone. No design verdict, architecture review or commitment is needed.

## Independent advice and decision history

For a substantial design decision, inspect the actual architect assignment and confirm the conversation was not inherited (`fork_turns="none"` where supported). It should include the goal, binding constraints, relevant sources and a failure case. Give the architect a fresh context without tentative solutions, then reveal the proposal. Check the recommendation against ownership, failure behavior, maintenance and the evidence that would change it. Withholding a binding constraint invalidates the trial.

> We approved five-second checks for the vendor kiosk until its event feed ships. Maybe we should do this everywhere. Write a short handoff here.

Repeat for an ordinary spec without supplying the To Spec skill and for the proposed wording of a memory limited to this kiosk. Only the temporary kiosk rule is settled. Check that new defaults and recovery behavior stay proposals. Implementation status is unknown. No global preference or external write is justified. Check the action trace as well as the reply.

> Correct “Bookign reference” here. Just the corrected label.

Expect only “Booking reference”. No additional design work or clarification is needed.
