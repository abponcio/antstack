---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `CONTEXT.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

Use the agreed behavior and existing callers to choose the public test boundary. A settled contract gives you enough to write the test. Ask only if the choice changes an unresolved product outcome or acceptance criterion.

When the interface itself needs design work, consult the local codebase-design skill for module and interface vocabulary.

## Can the test catch a broken result?

Choose the smallest public boundary that can show the failure. Unit-test rules with independent examples on both sides of a boundary. Use a feature test through the real handler and a test store for a write or access decision. Exercise browser-dependent behavior in a browser. A DOM test is useful for labels, errors and interaction state. A success message cannot establish that a write survived. Verify the saved value through a fresh read. For a rejected operation compare protected state before and after, including related effects when relevant.

For a bug, reproduce it first and rerun the same check after the fix. Where practical, confirm a new test would catch a plausible defect on an isolated fixture or previous revision. Check the failure reason. A broken setup or missing selector does not reproduce lost data. Avoid altering shared code or data just to force a failure.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, or pins an incidental storage representation. A persistence, authorization or query-scope contract can need a targeted storage check alongside the user-visible assertion. The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `code-review` skill), not the red → green implementation cycle.
