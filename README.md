# Skills

Восемь личных скиллов Codex для обучения и работы над проектами. В репозитории хранятся инструкции, шаблоны и скрипты. Учебные записи остаются в локальном хранилище Obsidian.

| Скилл | Для чего нужен |
|---|---|
| [learner-profile](learner-profile/SKILL.md) | Уточнить цели, мотивацию и стиль общения. Проверить, нужна ли тема для ближайшего результата |
| [task-mentor](task-mentor/SKILL.md) | Решить задачу самостоятельно с подсказками, вместе с наставником или делегировать её. Получить ревью |
| [obsidian-learning](obsidian-learning/SKILL.md) | Сохранить теорию и исправленные ошибки, подобрать повторение по сроку |
| [programming-cards](programming-cards/SKILL.md) | После подтверждения завершения задачи сохранить карточки по языкам и пакетам |
| [weekly-learning-review](weekly-learning-review/SKILL.md) | Подвести итоги недели и выбрать приоритеты следующей |
| [learning-system-manager](learning-system-manager/SKILL.md) | Оценить нагрузку, способы проверки и долгосрочный план |
| [project-manager](project-manager/SKILL.md) | Вести задачи одного проекта в Notion |
| [workspace-manager](workspace-manager/SKILL.md) | Проверять устройство рабочего пространства Notion и контекст проектов |

## Начало работы

Помести нужные папки с `SKILL.md` в `~/.codex/skills/`, сохраняя их содержимое и остальные установленные скиллы. Для учебного цикла нужны `learner-profile`, `task-mentor` и `obsidian-learning`. Для карточек добавь `programming-cards`.

Цели, мотивация, стиль обратной связи и границы обучения собраны в [профиле ученика](learner-profile/SKILL.md). При адаптации под себя замени личные разделы. Помни о публичности репозитория.

> $learner-profile Объясни, пригодится ли мне эта тема сейчас. Покажи, как проверить результат.

> $task-mentor Дай одну задачу на повторение по Python. Дождись моей попытки, потом проверь и при необходимости начни с H1.

Задания появляются в чате. Наставник проверяет связь темы с целью, затем учитывает даты повторений и уровни помощи. Скрипт показывает все подходящие по сроку записи. Смысловую связь с целью проверяет наставник. Для обучения доступ к Notion не требуется.

## Хранилище и интервалы

Для существующего хранилища укажи его корень вместо `~/Obsidian/Main`. Скрипты используют Python 3.10+ и стандартную библиотеку. Инициализация добавляет только отсутствующие файлы. Существующие заметки нужно привести к формату [теории](obsidian-learning/assets/theory.md) и [ошибки](obsidian-learning/assets/error.md) отдельно.

```bash
python3 obsidian-learning/scripts/setup.py ~/Obsidian/Main
python3 obsidian-learning/scripts/review.py --vault ~/Obsidian/Main --topic pandas --limit 3
python3 obsidian-learning/scripts/review.py --vault ~/Obsidian/Main --all
```

Интервалы меняются в `Knowledge/Правила повторений.md` внутри хранилища. [Образец правил](obsidian-learning/assets/rules.md) описывает формат истории. Для отображения `Knowledge/Повторения.md` используется Dataview с обычными запросами. Скрипт читает Markdown напрямую.

## Проверка

```bash
python3 -m unittest discover -s obsidian-learning/scripts
```

Перед публикацией проверяй список файлов и изменения в Git. Изменения локальных скиллов становятся видны на GitHub после коммита и отправки.
