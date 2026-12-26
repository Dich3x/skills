# Skills

Eight personal Codex skills for learning and managing projects. This repository contains the English instructions, templates and scripts. Study notes and Russian translations of the instructions live in the local Obsidian vault.

| Skill | Purpose |
|---|---|
| [learner-profile](learner-profile/SKILL.md) | Set goals, motivation and communication preferences. Decide whether a topic helps with the next learning outcome. |
| [task-mentor](task-mentor/SKILL.md) | Work through a task independently with hints, collaborate, delegate implementation or request a review. |
| [obsidian-learning](obsidian-learning/SKILL.md) | Record theory and corrected errors, maintain linked topic maps and select relevant practice when due. |
| [programming-cards](programming-cards/SKILL.md) | Save programming cards by language and package after the learner confirms completion. |
| [weekly-learning-review](weekly-learning-review/SKILL.md) | Reflect on the week and plan next week's practice in chat. |
| [learning-system-manager](learning-system-manager/SKILL.md) | Assess workload, methods of checking understanding and long-term learning strategy. |
| [project-manager](project-manager/SKILL.md) | Manage the backlog of one Notion project. |
| [workspace-manager](workspace-manager/SKILL.md) | Check the structure of a Notion workspace and maintain project context. |

## Getting started

Place the skill directories you need in `~/.codex/skills/`. Preserve their contents and any other installed skills. For mentoring, install `learner-profile`, `task-mentor` and `obsidian-learning`. Add `programming-cards` for programming flashcards.

The [learner profile](learner-profile/SKILL.md) defines goals, motivation, feedback preferences and scope. If you reuse these skills, adapt the personal sections to your own needs. Remember that this repository is public.

> $learner-profile Explain whether this topic will help me now and how I can verify the result.

> $task-mentor Give me one Python review exercise. Wait for my attempt, check it and start with H1 if I need a hint.

Exercises appear in chat. The review script lists notes by due date. The mentor checks relevance to the learner's goals before prioritizing the eligible topics by deadline and assistance level. Learning works without access to Notion.

## Vault and review intervals

Replace `~/Obsidian/Main` with the root of your existing vault. The scripts use Python 3.10+ and the standard library. Setup adds missing files only. Adapt existing notes separately to the [theory](obsidian-learning/assets/theory.md) and [error](obsidian-learning/assets/error.md) templates.

```bash
python3 obsidian-learning/scripts/setup.py ~/Obsidian/Main
python3 obsidian-learning/scripts/review.py --vault ~/Obsidian/Main --topic pandas --limit 3
python3 obsidian-learning/scripts/review.py --vault ~/Obsidian/Main --all
```

Edit intervals in the vault's review rules note under `Knowledge/`. The [rules template](obsidian-learning/assets/rules.md) describes the history format. The templates and review labels use Russian to match the vault. The [review table](obsidian-learning/assets/table.md) uses standard Dataview queries. The script reads Markdown directly.

## Topic maps

Each folder under `Knowledge/Theory` and `Knowledge/Errors`, including both roots, has a linked map. Open the two root maps from the [knowledge index](obsidian-learning/assets/index.md). To plan a lesson, point the mentor at a subject or package map. It summarizes coverage, related errors and review evidence. A note alone cannot establish mastery.

> $task-mentor Use the pandas map to suggest one next step toward my ML goal. Link the map and explain the choice.

The skill refreshes maps after editing study notes or history. After manual edits, keep the one-line `summary` property current and run the first command below. The second checks for stale maps without writing. Keep personal additions outside the generated markers. Map files use ordinary Obsidian links and need no plugin.

```bash
python3 obsidian-learning/scripts/maps.py --vault ~/Obsidian/Main --write
python3 obsidian-learning/scripts/maps.py --vault ~/Obsidian/Main
```

## Tests

```bash
python3 -m unittest discover -s obsidian-learning/scripts
```

Review the file list and Git diff before publishing. Local changes appear on GitHub after you commit and push them.
