# Повторения

[[Knowledge/Правила повторений|Правила и интервалы]] · [[Knowledge/База знаний|База знаний]]

Одна строка на тему. Прочерк в дате означает, что повторений ещё не было. Столбец «Ошибка, дней назад» отсчитывает время с последнего исправления. Помощь относится к последнему решению или исправлению. Работа агента в число повторений не входит.

```dataview
TABLE WITHOUT ID file.link AS "Тема",
 choice(type = "learning-error", "Ошибка", "Теория") AS "Вид",
 length(hist) AS "Повторов",
 default(recent, "—") AS "Последнее",
 choice(recent, (date(today) - default(recent, date(today))).days, "—") AS "Дней назад",
 choice(type = "learning-error", default(level, default(help, "—")), "—") AS "Помощь",
 choice(type = "learning-error" AND fixed, (date(today) - default(fixed, date(today))).days, "—") AS "Ошибка, дней назад"
FROM "Knowledge/Theory" OR "Knowledge/Errors"
WHERE type = "learning-theory" OR type = "learning-error"
FLATTEN list(filter(file.lists, (s) => meta(s.section).subpath = "История повторений")) AS entries
FLATTEN list(filter(entries, (s) => !contains(s.text, "агент"))) AS credit
FLATTEN list(unique(sort(nonnull(map(credit, (s) => date(split(s.text, " ")[0])))))) AS hist
FLATTEN hist[length(hist)-1] AS recent
FLATTEN map(entries, (s) => split(s.text, " ")[1])[length(entries)-1] AS level
FLATTEN list(filter(entries, (s) => endswith(s.text, "!"))) AS again
FLATTEN default(map(again, (s) => date(split(s.text, " ")[0]))[length(again)-1], date(date)) AS fixed
SORT recent ASC, file.name ASC
```

Данные берутся из раздела «История повторений» каждой заметки. Для отображения таблицы нужен Dataview. Подбор заданий работает и без плагина.
