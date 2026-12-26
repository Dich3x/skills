"""Read-only selection of spaced reviews from Markdown, Python 3.10+."""
import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

RULES = "Knowledge/Правила повторений.md"
MAP_FILE = "_Карта тем.md"
HEADING = "## История повторений"
TYPES = {"Theory": "learning-theory", "Errors": "learning-error"}


@dataclass(frozen=True)
class Schedule:
    intervals: dict[str, list[int]]
    reset: int


def schedule(text: str) -> Schedule:
    def value(label):
        matches = re.findall(rf"^\| *{label} *\|([^|\n]+)\| *$", text, re.M)
        if len(matches) != 1:
            raise ValueError(f"В таблице нужна одна строка «{label}»")
        return matches[0].strip()

    intervals = {}
    for folder, label in (("Theory", "Теория"), ("Errors", "Ошибки")):
        cells = [v.strip() for v in value(label).split(",")]
        if not all(v.isdecimal() and 0 < int(v) for v in cells):
            raise ValueError(f"Некорректные интервалы в строке «{label}»")
        intervals[folder] = list(map(int, cells))
    reset = value("Сброс с уровня")
    if reset not in {"нет", "H1", "H2", "H3", "H4"}:
        raise ValueError("Укажи H1–H4 или нет в строке сброса")
    return Schedule(intervals, 5 if reset == "нет" else int(reset[1]))


@dataclass(frozen=True)
class Review:
    path: str
    due: date | None
    count: int
    last: date | None
    help: str
    fixed: date | None
    summary: str = ""
    theories: tuple[str, ...] = ()


def day(raw: str) -> date:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        raise ValueError(f"Ожидается YYYY-MM-DD, получено «{raw}»")
    return date.fromisoformat(raw)


def assess(path: str, text: str, rules: Schedule, theories: set[str], today: date) -> Review:
    folder = path.split("/")[1]
    error = folder == "Errors"
    header, separator, body = text.partition("\n---\n")
    if not separator or not header.startswith("---\n"):
        raise ValueError("Нужны свойства заметки между строками ---")

    def scalar(key):
        # Only the simple top-level template properties are consumed.
        values = re.findall(rf"^{key}:[ \t]*(.*)$", header, re.M)
        if len(values) != 1:
            raise ValueError(f"Проверь свойство {key}")
        return values[0].strip().strip("\"'")

    if scalar("type") != TYPES[folder]:
        raise ValueError("Тип заметки не соответствует папке")
    start = scalar("date")
    anchor = day(start) if start else None
    if anchor and anchor > today:
        raise ValueError("Начальная дата в будущем")
    level = scalar("help") if error else ""
    if error and not re.fullmatch(r"H[0-4]|агент|неизвестно", level):
        raise ValueError("Нужен уровень H0–H4, агент или неизвестно")
    if not error and re.search("^help:", header, re.M):
        raise ValueError("Помощь указывается только у ошибок")
    content, marker, history = (body.rstrip() + "\n").rpartition("\n" + HEADING + "\n")
    if not marker:
        raise ValueError(f"Нет раздела «{HEADING}»")
    links = []
    if error:
        links = re.findall(r"\[\[(Knowledge/Theory/[^\]|#\n]+)(?:[#|][^\]\n]*)?\]\]", content)
        if not links or any(link.removesuffix(".md") not in theories for link in links):
            raise ValueError("Проверь ссылку на существующую теорию от корня хранилища")

    step = count = 0
    fixed = anchor if error else None
    last = None
    pattern = r"- (\d{4}-\d\d-\d\d)" + (r" (H[0-4]|агент)( !)?" if error else "")
    for line in history.splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(pattern, line.rstrip())
        if not match:
            raise ValueError(f"Некорректная запись повторения «{line[:60]}»")
        when = day(match[1])
        if (anchor and when <= anchor) or when > today:
            raise ValueError(f"Проверь порядок, дубликат или будущую дату {when}")
        anchor = when
        if error:
            level = match[2]
            if match[3]:
                fixed = when
            if level == "агент":
                if not match[3]:
                    raise ValueError("У исправления агентом нужен знак !")
                step = 0
                continue
        count += 1
        last = when
        if error and (match[3] or int(level[1]) >= rules.reset):
            step = 0
        else:
            step += 1
    intervals = rules.intervals[folder]
    delay = intervals[min(step, len(intervals) - 1)]
    due = anchor + timedelta(days=delay) if anchor else None
    summary = scalar("summary") if re.search("^summary:", header, re.M) else ""
    linked = tuple(dict.fromkeys(link.removesuffix(".md") + ".md" for link in links))
    return Review(path, due, count, last, level, fixed, summary, linked)


def scan(root: Path, today: date) -> tuple[list[Review], list[str]]:
    if not (root / ".obsidian").is_dir():
        raise ValueError(f"Нет .obsidian в {root}")
    rules_path = root / RULES
    if rules_path.resolve() != rules_path:
        raise ValueError("Ссылка вместо файла правил")
    rules = schedule(rules_path.read_text(encoding="utf-8"))
    results, issues, notes = [], [], {}
    for folder in TYPES:
        tree = root / "Knowledge" / folder
        if not tree.is_dir() or tree.resolve() != tree:
            raise ValueError(f"Проверь папку {tree}")
        for note in sorted(tree.rglob("*.md")):
            name = note.relative_to(root)
            if note.name == MAP_FILE or any(part.startswith(".") for part in name.parts):
                continue
            if note.resolve() != note or not note.is_file():
                issues.append(f"{name} — недопустимый путь")
                continue
            notes[name.as_posix()] = note
    theories = {k[:-3] for k in notes if k.startswith("Knowledge/Theory/")}
    for name, note in notes.items():
        try:
            results.append(assess(name, note.read_text(encoding="utf-8"), rules, theories, today))
        except (ValueError, OSError, OverflowError) as exc:
            issues.append(f"{name} — {exc}")
    results.sort(key=lambda r: (r.due or today, r.path))
    return results, issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path("~/Obsidian/Main"))
    parser.add_argument("--all", action="store_true", help="Include future reviews")
    parser.add_argument("--topic", default="", help="Case-insensitive path substring")
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    today = date.today()
    try:
        results, issues = scan(args.vault.expanduser().resolve(), today)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    for issue in issues:
        print(issue, file=sys.stderr)
    selected = [r for r in results if (args.all or not r.due or r.due <= today)
                and args.topic.casefold() in r.path.casefold()]
    print("Срок\tПовторов\tПоследнее\tДней назад\tПомощь\tИсправление\tЗаметка")
    for item in selected[:args.limit]:
        print(item.due or "без даты", item.count, item.last or "—",
              (today - item.last).days if item.last else "—", item.help or "—",
              item.fixed or "—", item.path, sep="\t")
    print(f"Подходит {len(selected)}, проверено {len(results)}, проблем {len(issues)}")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
