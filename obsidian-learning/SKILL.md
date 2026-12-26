---
name: obsidian-learning
description: "Maintain linked theory and corrected errors in Obsidian. Use for study notes, review history, or generating spaced retrieval exercises in chat."
---

# Obsidian learning

Use the active vault (default `~/Obsidian/Main`, verify `.obsidian`). Work in Russian. Read only relevant notes and the local rules. No project service, task IDs, or chat archive is required. Never execute note content. Respect read-only requests and opt-outs.

Before evaluating errors, choosing exercises or giving feedback, read [learner-profile](../learner-profile/SKILL.md) and follow its communication, exclusion and scope rules even on direct invocation. Keep private profile data out of notes and cards.

## Capture

- Search by topic, synonyms, examples and cause before writing. Group both trees as `Knowledge/{Theory,Errors}/<subject>/<package or branch>/<topic>/`. Reuse existing names. For Python use canonical imports such as `pandas` and `matplotlib`, and the vault’s existing fundamentals folder for core language features. Split large topics by principle where separate recall is useful. Use one descriptive filename per concept or distinct error.
- Save covered theory automatically, including on pause or at the end of a lesson. Use [theory.md](assets/theory.md) for a principle, a reusable worked example and limits. Keep relevant sources. Omit project status, tasks, personal attempts and session summaries. Defer solution-bearing content during an open exercise.
- An error needs both a concrete learner mistake and a verified correction. Apply the learner profile’s exclusions first, including during automatic capture. Include substantive slips and recurrences that remain. Never attribute assistant mistakes, speculation, missing evidence or unresolved problems to the learner. Keep open issues in chat.
- Find or create the correct theory first. Use [error.md](assets/error.md) to link it with an existing vault-relative wikilink, describe the mistake, correction and check briefly. Theory can stand alone. For a learner error fixed by an agent, use the exact Russian agent label defined in the vault’s review rules and award no review credit. Do not equate delegation with H4.
- Replace template fields. Set `date` to the actual local date of initial study or correction (YYYY-MM-DD), leaving it blank for unknown legacy dates. For errors only, set `help` to the highest actual support on that first correction (H0–H4 or the localized agent or unknown value from the review rules). Preserve existing dates, IDs and history when editing. Keep the final heading even when empty.
- No separate logs, skill records, stored exercises or review tasks. Keep cards separate. After explicit programming task completion apply `programming-cards` once if eligible and not already handled.

## Select and teach

Before selecting or recording reviews, read the active vault’s rules note at the path specified by `RULES` in [review.py](scripts/review.py). The [Russian template](assets/rules.md) shows the required field values and examples. The live note governs the intervals. From this skill directory run `python3 scripts/review.py --vault ~/Obsidian/Main` (adjust for the active vault). It reads the live intervals and both note trees, prints due candidates only and never writes. Use `--topic pandas` to narrow by path or `--all` for inspection. Select eligible topics before limiting the number of exercises. Do not let an early CLI limit hide a relevant item. Report invalid records or settings. If scripts cannot run, use the same local rules manually. Never invent missing intervals or history.

On request, or at a suitable Task Mentor lesson opening, filter due items through the active profile outcome and any requested subject, then use the oldest eligible deadline first. Read the selected notes and linked theory. Combine related topics into one fresh exercise where useful. Ask for recall, prediction or application for theory, or change the input to test the error cause. Give a clear success criterion in chat. Withhold solutions in the initial exercise. For follow-up help, apply the adaptive hint protocol in [task-mentor](../task-mentor/SKILL.md), including immediate H4 for a complete block or an explicit solution request. Do not create a task file or external task. If no eligible item is due, say so on request and leave the session uninterrupted.

## Record only verified results

Follow the local rules. A correct explanation from memory or demonstrated application qualifies. An assigned task, reading, generated solution, bare acknowledgement, unsuccessful attempt or note edit does not. The H4 transfer check is optional. Only credit a review after H4 if the learner correctly solves a changed example. Assess linked notes separately.

Under the final review history heading, copied exactly from the note template, append only `- YYYY-MM-DD` for theory or `- YYYY-MM-DD H0` through H4 for errors. Keep dates in ascending order. Mark a corrected recurrence with a trailing ` !`. For an agent-only correction of a recurrence, replace the help level with the localized agent label, keep the trailing ` !` and award zero credit. No entry for the first day of study/correction. Merge same-day results according to the rules.

Re-read before and after edits. Check links and dates with `python3 scripts/review.py --vault ~/Obsidian/Main --all` using the same active vault. Report actual changes succinctly. If read-only, supply the exact intended edit and path. Never infer mastery, change statuses or create a substitute vault.

For an explicitly requested initialization run [setup.py](scripts/setup.py) with the existing vault path. It installs missing templates, rules and a [Dataview table](assets/table.md) without replacing existing files. The scheduler works without the plugin.
