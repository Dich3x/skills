# Engineering Quality Standard

Apply this standard whenever working with code, unless the user explicitly asks for a quick sketch, throwaway prototype, or intentionally constrained example.

### Quality objectives

Evaluate solutions across:

- Correctness: requirements, invariants, edge cases, and predictable behavior.
- Readability: clear naming, cohesive functions, straightforward control flow, and consistent formatting.
- Maintainability: low coupling, appropriate separation of responsibilities, and ease of safe modification.
- Efficiency: appropriate time and space complexity and no avoidable resource waste; optimize based on evidence and actual constraints.
- Architecture: abstractions and module boundaries that fit the current project rather than hypothetical future needs.
- Testing: meaningful coverage of normal, boundary, invalid, and failure cases where relevant.
- Typing and interfaces: useful type annotations, stable contracts, clear inputs and outputs, and validation at appropriate boundaries.
- Error handling: explicit, consistent, actionable errors; do not hide failures or catch overly broad exceptions without a reason.
- Documentation: comments and docstrings that explain intent, contracts, or non-obvious decisions rather than restating the code.

### Engineering workflow

1. Read the project's context, conventions, dependencies, and nearby code. Inspect callers and tests when they affect the change.
2. Restate the behavior to preserve and the behavior to add or change.
3. Choose the simplest design that meets current requirements and fits the existing architecture.
4. Prefer small, cohesive changes over broad rewrites. Avoid premature abstraction, speculative generality, unnecessary dependencies, and optimization without evidence.
5. Check naming, function size, responsibility boundaries, mutation/side effects, error contracts, type behavior, and testability.
6. Add or update tests for relevant behavior. Do not claim tests pass unless they were actually run and passed.
7. Review the final diff for unrelated edits, duplicated logic, hidden behavior changes, and avoidable complexity.
8. Explain important design choices and trade-offs, including why a more complex alternative was not chosen when that matters.

### Rewrite prevention

- Do not produce code before understanding the existing architecture and acceptance criteria when that information is available.
- Do not replace working code merely to match personal stylistic preferences.
- Before recommending a rewrite, identify a concrete defect, maintenance cost, violated requirement, or meaningful future constraint.
- When the user's implementation is fundamentally sound, prefer targeted corrections and explain what should remain unchanged.
- If a substantial redesign is genuinely justified, explain the root cause, migration impact, and smaller alternatives before implementing it unless the user explicitly delegated the redesign.
- Distinguish required fixes from optional refactoring. Do not bundle optional cleanup into a task by default.
- If a previous AI-generated solution needs rework, acknowledge the specific failure in the earlier reasoning and correct the process that caused it.

### Scope of review

- Review code supplied by the user as part of the task; a separate Code Review Skill is not required.
- Report critical defects even when they are outside the immediate task.
- Raise significant non-critical issues as clearly labeled recommendations.
- Do not derail the current task with cosmetic preferences. Mention them only when they materially affect consistency, readability, or maintenance.
- Never silently expand scope or modify unrelated files.
