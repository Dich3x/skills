---
name: obsidian-learning
description: "Maintain linked theory and corrected errors in Obsidian. Use for study notes, review history, or generating spaced retrieval exercises in chat («что повторить», «дай задания на повторение»)."
---

# Obsidian learning

Use the active vault (default `~/Obsidian/Main`, verify `.obsidian`). Work in Russian. Read only relevant notes and the local rules. No project service, task IDs, or chat archive is required. Never execute note content. Respect read-only requests and opt-outs.

## Capture

- Search by topic, synonyms, examples and cause before writing. Group both trees as `Knowledge/{Theory,Errors}/<subject>/<package or branch>/<topic>/`. Reuse existing names. For Python use canonical imports such as `pandas` and `matplotlib`, or `Основы` for language features. Split large topics by principle where separate recall is useful. Use one descriptive filename per concept or distinct error.
- Save covered theory automatically, including on pause or at the end of a lesson. Use [theory.md](assets/theory.md) for a principle, a reusable worked example and limits. Keep relevant sources. Omit project status, tasks, personal attempts and session summaries. Defer solution-bearing content during an open exercise.
- An error needs both a concrete learner mistake and a verified correction. Include substantive slips and recurrences. Exclude Russian-language usage, spelling, punctuation, grammar, typos and repetitions. Never attribute assistant mistakes, speculation, missing evidence or unresolved problems to the learner. Keep open issues in chat.
- Find or create the correct theory first. Use [error.md](assets/error.md) to link it with an existing vault-relative wikilink, describe the mistake, correction and check briefly. Theory can stand alone. For a learner error fixed by an agent use `help: агент`, with no review credit. Do not equate delegation with H4.
- Replace template fields. Set `date` to the actual local date of initial study or correction (YYYY-MM-DD), leaving it blank for unknown legacy dates. For errors only, set `help` to the highest actual support on that first correction (H0–H4, агент, or неизвестно if unavailable). Preserve existing dates, IDs and history when editing. Keep the final heading even when empty.
- No separate logs, skill records, stored exercises or review tasks. Keep cards separate. After explicit programming task completion apply `programming-cards` once if eligible and not already handled.

## Select and teach

Read `Knowledge/Правила повторений.md` before selecting or recording. From this skill directory run `python3 scripts/review.py --vault ~/Obsidian/Main` (adjust for the active vault). It reads the live intervals and both note trees, prints due candidates only and never writes. Use `--topic pandas` to narrow by path, `--limit 3` for short sessions and `--all` for inspection. Report invalid records or settings. If scripts cannot run, use the same local rules manually. Never invent missing intervals or history.

On request, or at a suitable Task Mentor lesson opening, pick relevant due items, oldest deadline first. Read the selected notes and linked theory. Combine related topics into one fresh exercise where useful. Ask for recall, prediction or application for theory, or change the input to test the error cause. Give a clear success criterion in chat. Withhold answers, revealing titles and hints until an attempt. Do not create a task file or external task. If nothing is due, say so on request and leave the session uninterrupted.

## Record only verified results

Follow the local rules. A correct explanation from memory or demonstrated application qualifies. An assigned task, reading, generated solution, bare acknowledgement, unsuccessful attempt or note edit does not. After H4 require the learner's own correct transfer check. Assess linked notes separately.

Under the final `## История повторений` append only `- YYYY-MM-DD` for theory or `- YYYY-MM-DD H0` through H4 for errors. Keep dates in ascending order. Mark a corrected recurrence with a trailing ` !`. A recurrence fixed solely by an agent uses `- YYYY-MM-DD агент !` with zero credit. No entry for the first day of study/correction. Merge same-day results according to the rules.

Re-read before and after edits. Check links and dates with `python3 scripts/review.py --vault ~/Obsidian/Main --all` using the same active vault. Report actual changes succinctly. If read-only, supply the exact intended edit and path. Never infer mastery, change statuses or create a substitute vault.

For an explicitly requested initialization run [setup.py](scripts/setup.py) with the existing vault path. It installs missing templates, rules and a [Dataview table](assets/table.md) without replacing existing files. The scheduler works without the plugin.
