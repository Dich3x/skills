---
name: programming-cards
description: "Prepare active-recall cards from explicitly completed programming tasks and append unique cards to Obsidian by language and package. Use for explicit card previews or corrections too. Passing tests alone never triggers saving."
---

# Programming Cards

When the user explicitly confirms that a programming question has been resolved or a programming task is complete, extract durable knowledge from the completed work and prepare a small set of active-recall cards.

## Trigger conditions

For a preview, return Markdown in chat without writing. For an explicit correction, locate the existing card by ID or unique question, edit only the requested content, preserve the ID and verify the result. If the match is ambiguous, ask which card to change. Neither operation requires closing a task.

Append new cards only when all of the following are true:

1. The task concerns programming, a programming language, a library, an API, a development tool, or a software-engineering concept.
2. The user explicitly confirms completion (for example: "we solved it", "the task is done", "ready to close").
3. The result contains durable knowledge worth retaining.

Do not trigger merely because implementation is finished, tests pass, the assistant believes the task is complete, or the user pauses the work. If the user appears to be closing the task but confirmation is ambiguous, clarify before writing. If the user asks to skip cards for a particular task, do so.

## Source and selection rules

- Apply the assessment exclusions in [learner-profile](../learner-profile/SKILL.md) to card material. Keep the existing completion trigger. Never add lessons or private motivations to cards.
- Use the current task discussion, user-provided files, and the final accepted implementation or explanation.
- Include only facts that were established, verified, or explicitly accepted by the user. Exclude disproven hypotheses, intermediate mistakes, and speculative recommendations.
- Do not create cards for task-management procedures, transient debugging details, incidental commands, or facts unlikely to be useful again.
- Create usually 1–5 high-value cards. Prefer fewer cards over padding the set.
- Each card must test one atomic piece of knowledge and support active recall. Prefer questions that ask the user to explain, compare, predict behavior, or choose an appropriate construct.
- Use exactly one category per card: `concept` (concepts, mechanisms, rules, distinctions), `syntax` (language syntax and constructs), `api` (functions, methods, classes, signatures, parameters, return values, behavior), or `pattern` (reusable design and implementation approaches).
- Include the relevant programming language or library in the tags. Avoid near-duplicate cards.
- Keep answers concise but self-contained. Include a minimal code example only when it materially improves understanding.
- For API cards, specify parameters, defaults, return values, mutation behavior, exceptions, and version-specific details only when supported by evidence.
- Do not add difficulty, learning status, due dates, or review schedules.

## Card format

Use this Markdown structure for each card, with a blank line between cards:

```markdown
<!-- CARD:START id="python-concept-iterable-vs-iterator" -->
### [Python · concept] Iterable vs Iterator

**Question:** How does an iterable differ from an iterator?

**Answer:** An iterable is an object from which an iterator can be obtained with `iter(obj)`. An iterator maintains traversal state, returns the next item with `next()`, and is itself iterable.

**Source:** [[Iterables and Iterators]]
**Tags:** #python #concept #iteration
<!-- CARD:END -->
```

Requirements:

- IDs must be stable, unique, lowercase, and hyphen-separated; derive them from the language/library, category, and topic.
- The heading must include the language or library and the category.
- Include exactly one Question and one Answer.
- Add an Example only when it materially improves recall or understanding.
- Use a Source wikilink only if the corresponding Obsidian note exists. Otherwise provide a brief source description or omit the field; never invent a note.
- Tags must include the language/library and category, plus only a few useful topic tags.
- Do not add YAML frontmatter or status fields.

## Storage and file handling

Use Russian for question and answer text by default. Keep the exact English field labels, markers and immutable IDs for the future review application. Link an existing theory or corrected error note in Source when relevant. Cards do not advance the linked note’s review history. Keep scheduling and review history outside this file.

Use one file per package at `Knowledge/Cards/<Language>/<package>.md`, e.g. `Python/pathlib.md`, `Python/pandas.md` or `Python/matplotlib.md`. Use the canonical import package, never an alias like pd. Keep distinct standard library modules. Use _core for language fundamentals and _design for general engineering patterns. For scoped names encode path separators and unsafe filename characters with percent encoding. Preserve the canonical package in tags where possible. Assign one primary package and tag related packages. Check IDs and equivalent questions across all decks and legacy Markdown card files before writing. Exclude templates and backups. Never silently migrate older files.

Treat this path as relative to the root of the user's Obsidian vault. On this machine check `~/Obsidian/Main/.obsidian` first. Determine the actual vault path or file location from the project context or an available filesystem integration before writing. If the vault path or file cannot be determined, ask the user for the path or access. Never silently create a second file or claim that cards were saved when they were not.

- If the file exists, read its current contents before editing.
- Append new cards to the end. Preserve all existing cards and other content.
- If the file does not exist but the vault path is confirmed, create it with the heading `# <Language> · <package>`, then add the cards.
- Never overwrite, clear, rename, split, or restructure the file.
- Check existing IDs and questions before appending; skip duplicates. Modify an existing card only when the user explicitly asks for a correction or replacement.
- If direct file access or editing is unavailable, provide the exact Markdown block for manual insertion and clearly state that the file was not changed.

## Verification and reporting

If an ID already identifies a different question, refine the topic slug for the new card. Preserve the existing ID. If the file changed during drafting, repeat the duplicate check against the latest contents. After an interrupted write, inspect the destination before retrying. Stop on incomplete markers and report the affected block instead of appending another copy.

Re-read the appended section and verify markers, IDs, formatting and count. Report added and skipped counts and the destination. Distinguish an unverified write from a confirmed save. If all candidates are duplicates, leave the file untouched.

This workflow does not close tasks, change task status, record progress, or claim that the user has mastered the material. The user remains responsible for confirming completion and managing task status. Do not interrupt unfinished implementation or mastery checks to create cards. If the completed task produced no durable knowledge worth retaining, create no cards and briefly explain why.
