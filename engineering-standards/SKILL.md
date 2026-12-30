---
name: engineering-standards
description: "Design, implement, refactor and review maintainable software. Use when building a project, adding features, fixing bugs, changing APIs or storage, choosing architecture, or reviewing code for correctness, readability, coupling and testability. Skip unrelated writing and purely conceptual questions."
---

# Engineering Standards

Make the requested behavior easy to find, change and verify. Respect the user's scope, the project's conventions and any teaching or review limits. Keep a small change small. Apply the checks internally and surface only consequential decisions.

## Establish the contract

1. Read the applicable project instructions, relevant build and test commands, and one neighboring implementation. Check the working tree for changes to preserve. Trace the affected path from a real caller through decisions and side effects to the visible result.
2. Identify the expected outcome, a behavior that must stay unchanged, and the most costly plausible failure. Use a concrete example to resolve ambiguity. Ask only when the answer would materially change correctness, compatibility or the requested scope.
3. Match the work to the request. For design only, explain the proposed boundaries and trade-offs. For review only, inspect and report without editing. For an implementation, carry the change through verification. Preserve hint limits and leave the learner's part to them during guided work.

## Design before editing

For a local fix, reproduce the problem and identify the cause. For a new project, a change across modules or a structural refactor, read [Choosing boundaries](references/architecture.md). Before substantial edits, briefly state where the rule lives, who owns state, how data flows and how to prove the change works. Compare alternatives only when the trade-off affects the outcome.

- Group code that changes for the same reason. Give each invariant and each mutable value one authoritative owner per trust boundary. Derive secondary views or define how they stay consistent.
- Keep business decisions independent of presentation and storage details. Translate external input at the edge, coordinate effects in the use case and expose a small public contract. Pass dependencies explicitly. Avoid import cycles and reaching through another module into its internals.
- Start with the simplest viable implementation. Justify each new layer, interface, dependency or service by the current problem it solves. Reuse an existing capability when it fits. Check maintenance cost and compatibility before adding a dependency.
- Predict one likely follow-up from the requirements. Name the code that should change and the code that should stay untouched. If one policy change would require synchronized edits in unrelated features, fix its ownership now. Leave the hypothetical feature unimplemented.

## Write for the next maintainer

- Use the project's domain vocabulary. Name functions by intent and effects, values by meaning and units, and booleans as predicates. Replace a confusing flag combination with named operations or explicit states when invalid combinations are possible.
- Keep a function at a coherent level of detail. Use early exits for exceptional paths. Extract a named decision, transformation or effect when it can be understood independently. Avoid arbitrary line limits, pass-through wrappers and catch-all utility modules.
- Make inputs, outputs, mutation, absence and failure explicit in types or contracts. Validate external data before relying on it. Protect business invariants wherever state can change. Keep secrets and sensitive payloads out of code, errors and logs.
- Catch failures where recovery or translation is possible. Preserve their cause and return useful diagnostics. Define what remains after a partial failure. Release resources on success, error and cancellation. Retry only when repeating the operation is safe.
- Follow the formatter and language idioms. Explain a non-obvious constraint or trade-off in a comment when names and tests cannot convey it. Update affected examples, public documentation and configuration together.
- Work in small, testable steps. Keep behavior changes distinguishable from mechanical moves. Preserve public behavior unless the task calls for a change. Avoid unrelated rewrites, speculative options and incidental formatting churn.

## Verify and revise

1. Add or update a behavioral check for the changed contract. For a bug, demonstrate the regression before the fix when practical. For a refactor, pin existing behavior before moving it. When replacing a mechanism, compare old and new results on a valid input near the changed boundary. Exercise the normal path and the relevant boundary or failure. Use [Verification by risk](references/verification.md) for UI, APIs, persistence, asynchronous work, CLI, libraries, data, ML and performance.
2. Run focused checks, then the applicable project checks for the affected scope, including formatting, lint, types, tests and build where configured. Exercise a real entry point when wiring changed. Distinguish baseline failures from regressions. Never weaken assertions, suppress diagnostics or skip failing checks to manufacture a pass.
3. Review the complete change, including new files, as a maintainer. Trace the success and failure paths. Check the predicted follow-up against the actual code. Remove accidental duplication, unnecessary indirection, stale paths and unrelated edits introduced by the change. Fix issues in scope and rerun affected checks.
4. Report what changed, the key design choice when it matters, what actually ran and what remains uncertain. If blocked, identify the unverified behavior and a concrete way to check it. Avoid claiming readiness from a build alone.

## Review without taking over

Lead with consequential findings in descending order of impact. For each, cite the location, triggering input or sequence, observed or likely consequence, and a focused correction or regression check within the agreed guidance level. Separate required fixes from optional improvements. Tie maintainability findings to a concrete change that would be risky or expensive. If no material issue is found, say so and identify any coverage gaps.
