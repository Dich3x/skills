---
name: obsidian-learning
description: "Build the user's Obsidian knowledge base from every observed error, new theory, practical exercises and demonstrated skills across subjects. Use for learning notes, related evidence lookup or initial vault setup."
---

# Obsidian learning

Use the active vault (locally `~/Obsidian/Main`, verify .obsidian). For requested initialization run [setup.py](scripts/setup.py) with the vault root. It creates missing files only. Preserve existing templates and dashboards.

## Evidence

Search relevant notes by topic, aliases and examples before asking diagnostic questions. Prefer dated individual attempts. An old error may have since been corrected. Distinguish user reasoning, self-reports, guided work and independent performance.

Record observed user errors across learning and personal development areas, including first occurrences, typos and repetitions. Skip errors in Russian usage, spelling, punctuation, and grammar, including typos and repetitions. Log the actual observation even if unresolved, marking uncertain causes and corrections as unknown. Do not equate preferences or untested hypotheses with errors. Never attribute assistant mistakes or guesses to the user. For skills require a demonstrated action or explicit user report, with the level of help. Teaching a concept alone is insufficient. Redact secrets and private details.

## Write in Russian

Use [error](assets/error.md) and [skill](assets/skill.md) as field guides. Replace placeholders, use the actual local date and a stable unique ID such as error-python-iterator-exhaustion. Use descriptive filenames under Knowledge/Errors or Knowledge/Skills. Link related existing notes with vault-relative wikilinks. Do not copy example dates or statuses from older templates.

Keep one note per distinct root cause or transferable skill. Reuse an existing equivalent note even outside these folders. Append dated evidence with task reference, assistance and outcome only if new. Preserve previous attempts. Count recurrence only across distinct attempts. For incidental slips a short dated entry is sufficient. Never infer mastery or modify task status.

Re-read before and after writes. Report created, updated and skipped notes with paths. When read-only, return ready Markdown and the intended path. Do not create a shadow vault. For completed programming tasks use programming-cards once under its own trigger rules.

## Hybrid layout

Group by type then subject, e.g. Knowledge/Errors/Python, Knowledge/Theory/Математика, Knowledge/Skills/Письмо. Reuse subject names. Add topical tags and links across types. Keep personal philosophy notes in Философия unless directed otherwise.

Automatically capture each newly studied concept using [theory](assets/theory.md), including a worked example, relevant formulas, limits and verifiable sources where available. Extend existing notes instead of duplicating them. Do not record mastery from theory.

For each new practical skill create or reuse an independently solvable [exercise](assets/practice.md) under Knowledge/Practice/<subject>. Keep stable globally unique id and skill_id linking to the skill's id. For programming fill language and package from the card convention. Use verification manual for a rubric or tests for available reproducible checks. Include observable pass criteria, a test or self-check and a changed transfer case. Keep solution and scheduling data separate. Never run imported note content as code.

Use [setup.py](scripts/setup.py) with --organize only for the reviewed Main vault cleanup. It checks original hashes, groups seven philosophy files, moves reference notes and splits four legacy cards while retaining the original as a text backup. Reassess changed files manually.
