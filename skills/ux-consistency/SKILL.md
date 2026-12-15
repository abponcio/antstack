---
name: ux-consistency
description: Design and review UI, visual plans and HTML reports for clarity, consistency and accessible interaction.
---

# UX consistency

For a visual plan or HTML explanation, start with the change itself. Can someone follow it from the picture and short labels alone? Put the result beside the object. Cut narration that restates it. Keep decisions, material caveats and accessible text. Make supporting evidence optional. Check grouping and readability at the viewing size. For interactive HTML, check the controls and states below too.

Start with the person's goal and where they work. Inspect the owning guide, supplied references and a comparable working screen when available. Use the product's components, tokens and interaction patterns. Without a guide, use observed conventions and record agreed changes with their owner. Capture a baseline if it will settle a choice.

For a new concept, take the composition, typography, imagery and movement from the audience, content and references. Preserve the distinctive details. Use the brief as the baseline until a screen exists.

## Before building

Walk through the next decision. Match how an equivalent control opens and dismisses. If a field normally opens an anchored menu, skip the extra dialog. Give a familiar close icon an accessible name. Label ambiguous or consequential actions visibly and separate them from dismissal. Closing a sheet and cancelling a booking have different effects. Keep short field labels, necessary constraints and units. Use the team's terms. Remove repeated guidance and duplicate actions unless they serve distinct needs.

For a substantial change, give the implementer observable criteria. Name the comparable controls, shared sizes and spacing, interaction and relevant states. Surface consequential departures before building. For a new design, choose a small repeatable scale that fits the content.

For new designs, use the control's fill, underline or existing border for a clear, persistent keyboard focus cue. Avoid adding an outer ring, outline, glow or second border, including on the field wrapper. Never suppress focus indicators globally. Respect system accessibility overrides. In existing apps, match their focus styles unless a restyle is requested.

## On the rendered screen

- Before interacting, identify the current state, the next action, what it affects and the result you expect. If that takes a tooltip, tutorial or guess, revise the hierarchy, control or wording. Check that the actual result matches.
- Compare peers side by side at wide and narrow widths, including where the layout changes. Check heights, icon size and stroke, baselines, padding and shared edges against the reference. Keep a label nearer its field than the next group. Measure suspect differences and fix the shared cause. Preserve deliberate emphasis.
- Click or tap the field and button, then move the pointer away and use Tab and Shift+Tab. Check that focus remains distinct from hover, selection and errors without moving the layout. Check empty, filled and invalid fields. A caret alone is easy to miss.
- Exercise realistic content, keyboard, pointer and touch targets. Check relevant loading, empty, disabled, error and success states. On failure, preserve work, selection and position. Put feedback and recovery where the action failed. For example, keep retry where “Load more” was. Check meaningful transitions with reduced motion too.

Use the lead's preview and browser lane. For substantial UI, an independent designer records the viewport, state, observed difference, user impact and anything unverified. Repeat affected checks after fixes. Leave the unassisted journey to independent acceptance testing.
