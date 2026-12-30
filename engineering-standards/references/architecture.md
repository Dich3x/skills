# Choosing boundaries

## Start with a change scenario

Trace one real operation from input to visible result. Mark who makes each decision, who may change state, and what must still be true after failure. Use these answers to place code. Logical responsibilities can share a file.

- **New project.** Start with a working path through the application and a test. Keep features that change independently in separate modules within one deployable unit unless real deployment constraints dictate otherwise. Follow framework conventions for routes, packaging and lifecycle. Create a directory when it has contents.
- **Existing application.** Find the closest working use case. Extend its owner through the public entry point. If copying the pattern would duplicate a rule or create a cycle, extract only the decision or operation that causes the conflict. Keep unrelated legacy code outside the change.
- **Library.** Design from a caller's example. Expose the smallest stable API, document mutation and failure, and keep internal representations private. Test from outside the package.
- **Small tool.** Keep parsing, transformation and output recognizable even inside a single file. Split when one part needs independent tests, reuse, or a different lifecycle.

## Decide whether complexity pays for itself

| Signal in the actual change | Smallest useful move | Evidence for going further |
|---|---|---|
| One function parses input, decides policy and writes data | Extract the decision as a named function with explicit inputs | Introduce a module if several operations share the invariant |
| Two callers must agree on eligibility | Share the decision and test boundary values once | Add a strategy when callers must select among real policies |
| Similar code follows independent rules | Keep it local and name each rule | Share a primitive if both depend on the same contract |
| A business rule imports a web or database type | Translate at the boundary and pass ordinary values | Introduce a narrow interface if the policy must call an external capability |
| Two features import each other's internals | Put the workflow in their caller, or move a shared rule to its owner | Merge the modules if they always change together and enforce one invariant |
| One operation requires changes in many unrelated files | Locate scattered decisions and put each under one owner | Enforce a recurring boundary violation with an existing dependency check |
| A shared service grows many optional flags | Separate operations by intent and share the common rule | Model distinct states or variants when combinations can be invalid |
| A component needs different scaling, isolation or release timing | Measure the constraint and isolate a module first | Split deployment only with a data owner, failure strategy and operational benefit |

Use **SOLID** as questions about a concrete design. Which requirement would make this unit change? Can a new variant preserve working callers? Does every implementation honor the same observable contract, including errors and side effects? Which operations does each consumer actually need? Can the policy be tested without booting external infrastructure? A function or a value may answer all five.

Apply **DRY** to knowledge. A duplicated business rule can diverge even when its implementations look different. Apply **KISS** and **YAGNI** by removing layers, extension points and configuration with no current job. Keep explicit boundaries that protect a real invariant even with one caller.

## Worked example — an export feature

A table view and a command line must export the same records. The request says hidden records stay private, the view respects the current filter, and the CLI exports every visible record.

1. Locate the existing visibility rule. Apply it in the trusted data path. Reuse it for both callers. Never send hidden records to the browser for filtering.
2. Keep the choice of filters with each caller. Share a query or function that accepts the permitted scope and filters. Give the encoder only the selected rows.
3. Keep the delivery mechanism local. The view downloads a file and the CLI writes a stream. Test selection on a mixed dataset, encoding on a value containing a delimiter, and one real delivery path per caller.
4. Predict the next edit. A second format should leave visibility untouched. A change to who may see a row should leave encoding untouched. If both require editing the same conditional in two handlers, move the decision to its owner now. Defer a format registry until multiple formats actually need discovery.

For a single local converter with no access model, keep a transform and a file operation. Omit the query layer entirely.

## Worked example — a growing settings screen

A screen loads a record, formats it, validates edits, saves on submit and shows a preview. Adding a second editor would copy most of the submit handler. Split along the reasons to change.

- Keep focus, a draft and cancel behavior with the editor. Derive the preview from the draft. Keep a single owner for the last confirmed record.
- Move the shared conversion and validation rules into named functions with value-based tests. Keep authoritative checks on the server when there is one.
- Reuse the project's existing persistence client. Translate its failures once. A failed save must leave the draft editable and the confirmed record intact. Only discard a draft after success if the user has not edited it since submission.
- Check that changing the preview layout leaves persistence untouched and adding a validation rule reaches both editors. Avoid a global store for state used only by one screen.

If the original screen already has these boundaries, extend them in place. File length alone is a poor reason to reorganize a project.

## Change an established boundary safely

Characterize the public behavior before moving it. Distinguish intended compatibility from a known bug. Extract one responsibility, move a caller, run focused checks and inspect the diff. Migrate remaining callers deliberately. Remove the old route only after checking imports, configuration, external users and stored formats.

For a breaking change, identify affected consumers, the order in which versions can coexist, and the recovery path. Prefer an additive transition when clients upgrade separately. Keep temporary adapters tied to a concrete removal condition. Record a durable decision in the project's existing documentation when future maintainers need its rationale, trade-off and reason to revisit it.
