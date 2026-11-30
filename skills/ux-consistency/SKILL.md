---
name: ux-consistency
description: Plan and review UI against the product brief, applicable design system and rendered interaction states.
---

# UX consistency

For an existing product, start with the user journey, the owning design guide or supplied reference, and a working screen that serves a similar purpose. Identify the shared components, tokens, layout and feedback patterns that the change can reuse. Capture the relevant baseline when a screenshot will help settle a design choice. For projects without a guide, use the application's observed patterns and record any agreed convention with its owner.

For a new concept, use the intended audience, content, setting and references to choose a direction. State one observable consequence, such as whether someone can read an order number from the pickup counter. Choose composition, type, imagery and motion to suit that use. The brief and intended interaction serve as the review baseline until a screen exists.

Before a substantial change, have the designer give the implementer observable acceptance criteria. Identify the relevant reference or brief, the controls, the expected keyboard and pointer behavior, and the relevant loading, empty, error, disabled or success states. Surface departures that change the user's experience before implementation.

After implementation, inspect the rendered journey with realistic, safe data. Check supported widths where the layout changes, visible focus, readable values and touch targets. Exercise the states identified above. Compare with the baseline and record concrete differences, their user impact and the screen or action that reproduces them. Coordinate use of the existing preview and browser with the lead.

For substantial UI changes, a designer independent of implementation reviews the result. Give the lead the environment, observed criteria, blocking differences and any unverified device or state. After a fix, repeat the affected interaction. Hand business outcomes to independent acceptance testing.
