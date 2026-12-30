# Verification by risk

Choose the smallest check that would fail for the specific defect. Test decisions with values, integrations with the real boundary when practical, and critical journeys through the public interface. Use isolated fixtures for destructive operations. Make the expected result independent of the implementation.

## UI and client state

- Identify the owner of persisted data, the editable draft, and derived display values. Decide what happens on cancel, refresh, navigation and failed save. Derive values when possible and define when a draft resets.
- Exercise the changed interaction with realistic data. Check keyboard operation, focus, accessible names and affected viewport sizes. Cover loading, empty, error and recovery states when they exist. Use a rendered check for layout and an interaction check for behavior.
- For async updates, resolve an older request after a newer one. Verify that obsolete responses cannot overwrite current data. Check cleanup on unmount or navigation.

## APIs, persistence and background work

- Check the public request and response shape, status or error type, and stored result. Include a denied or malformed request and verify that it caused no unauthorized effects. Enforce access at a trusted boundary.
- Identify which writes must succeed together. Exercise failure between steps and inspect durable state. Test constraints and transaction semantics on a compatible store. A mocked repository cannot establish database behavior.
- For retries and events, simulate a timeout after a successful write, duplicate delivery or concurrent update as appropriate. Define how to recognize the same operation, bound retries, and prevent duplicate effects. Account for external actions that a local rollback cannot undo.
- Rehearse a schema or file upgrade on representative old data. Check values, defaults and invariants after the upgrade, mixed versions if supported, and the recovery method. Avoid testing on live data.

## CLI, scripts and libraries

- Invoke the actual entry point or import the public package. Check result, exit status, standard output, diagnostics and resulting files as applicable. Preserve output consumed by other programs.
- Include a malformed input, missing resource or interrupted write. Check that existing data survives failure where promised. Use temporary files and explicit encodings. For a library, check aliasing or mutation of caller-owned inputs.
- When changing a parser, serializer or dependency, compare old and new behavior on at least one valid input that the new mechanism might reinterpret. For example, an option parser may treat a previously valid positional value starting with a dash as a flag. Preserve the existing invocation where possible. If two meanings collide, define precedence and document a way to express both.
- For a regression in a shared contract, run a representative downstream caller. Keep the failing example small enough to diagnose.

## Data pipelines and ML

- Use a small fixture with known expected values. Check schema, units, missing values, duplicates, row identity and ordering where relevant. Check whether a join silently drops or multiplies records.
- Separate fitting from applying learned transformations. Test that held-out rows cannot influence fitted state and that training and inference agree on feature names and order. Record data and model versions when reproducibility matters.
- Use tolerances justified by the computation and control random inputs for repeatable tests. Separate a pipeline smoke test from evidence about model quality.

## Performance and long-running tasks

- Reproduce the bottleneck with a representative size, workload and environment. Compare before and after under the same conditions. Report the measured quantity and any memory, latency or accuracy trade-off.
- Check work that scales with input size, including queries inside loops, repeated scans, unbounded queues and retained listeners. Verify resource release on cancellation and error. Prefer a deterministic assertion on the underlying work over a fragile wall-clock threshold.

## Assess the strength of the evidence

Read each new assertion as a falsifiable claim. For example, a failed-save test should inspect the value after reloading and the status shown to the user. Checking that a save method was called leaves both outcomes unknown. Where practical, demonstrate failure against the old behavior and success after the fix. Record any unavailable integration and the exact behavior left unverified.
