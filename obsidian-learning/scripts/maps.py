"""Build compact Obsidian topic maps from the two knowledge trees, Python 3.10+."""
import argparse
from collections import defaultdict
from datetime import date
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from review import MAP_FILE, TYPES, Review, scan

START = "<!-- learning-map:start -->"
END = "<!-- learning-map:end -->"
HEADER = "---\ntype: learning-map\n---\n"
LABELS = {"Theory": "Теория", "Errors": "Ошибки"}
PREVIEW = 5


def link(path: Path, label: str | None = None) -> str:
    if re.search(r"[#^|\[\]\\\r\n]", str(path)):
        raise ValueError(f"Недопустимый путь для вики-ссылки: {path}")
    return f"[[{path.with_suffix('').as_posix()}|{label or path.stem}]]"


def evidence(item: Review) -> str:
    parts = []
    if item.last:
        parts.append(f"повторений {item.count}, последнее {item.last}")
    else:
        parts.append("без повторений")
    if item.help:
        if item.help == "агент":
            parts.append("исправил агент")
        elif item.help == "неизвестно":
            parts.append("уровень помощи неизвестен")
        else:
            parts.append("самостоятельно (H0)" if item.help == "H0" else "помощь " + item.help)
        if item.fixed:
            parts.append(f"исправление {item.fixed}")
    return " · ".join(parts)


def render(folder: Path, children, direct, totals, errors) -> str:
    branch = folder.parts[1]
    other = "Errors" if branch == "Theory" else "Theory"
    peer = Path("Knowledge", other, *folder.parts[2:])
    title = " / ".join([LABELS[branch], *folder.parts[2:]])
    nav = [link(Path("Knowledge/База знаний.md"))]
    if len(folder.parts) > 2:
        nav.append(link(folder.parent / MAP_FILE, "↑ " + (
            folder.parent.name if len(folder.parts) > 3 else LABELS[branch])))
    if peer in totals:
        nav.append(link(peer / MAP_FILE, LABELS[other] + " по разделу"))
    size, checked = totals[folder]
    lines = [f"# {title}", "", " · ".join(nav), "",
             f"Заметок в разделе **{size}** · С повторениями **{checked}**", ""]
    if not size:
        lines.extend(["Пока нет учебных заметок.", ""])

    def entry(item):
        summary = item.summary
        if any(s in summary for s in ("[[", "]]", "<!--", "{{", "}}")) or summary in (">", "|", ">-", "|-"):
            raise ValueError(f"Нужно краткое однострочное поле summary без ссылок: {item.path}")
        suffix = f" — {summary}" if summary else ""
        lines.append(f"- **{link(Path(item.path))}**{suffix}")
        if item.help or checked:
            lines.append("  - " + evidence(item))
        for theory in item.theories:
            lines.append("  - Теория — " + link(Path(theory)))
        for error in errors.get(item.path, []):
            lines.append(f"  - Ошибка — {link(Path(error.path))} · {evidence(error)}")

    if direct[folder]:
        lines.extend(["## Темы" if branch == "Theory" else "## Исправленные ошибки", ""])
        for item in direct[folder]:
            entry(item)
        lines.append("")
    for child in children[folder]:
        total, repeated = totals[child]
        lines.extend([f"## {link(child / MAP_FILE, child.name)}", ""])
        if not total:
            lines.append("Пока нет учебных заметок.")
        elif total > PREVIEW:
            lines.append(f"Заметок **{total}** · С повторениями **{repeated}**")
            topics = [p.name for p in children[child]] + [Path(i.path).stem for i in direct[child]]
            preview = " · ".join(topics[:PREVIEW])
            if len(topics) > PREVIEW:
                preview += f" · ещё {len(topics) - PREVIEW}"
            lines.extend(["", preview])
        elif children[child]:
            # Show actual topics even when a small branch spans multiple levels.
            stack = [child]
            while stack:
                node = stack.pop()
                stack.extend(reversed(children[node]))
                for item in direct[node]:
                    info = f" · {evidence(item)}" if item.help or item.last else ""
                    lines.append(f"- {link(Path(item.path))}{info}")
        else:
            # Small leaf summaries let the mentor plan from a single package map.
            for item in direct[child]:
                entry(item)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def merge(current: str | None, section: str) -> str:
    block = START + "\n" + section + END
    if current is None:
        return HEADER + "\n" + block + "\n"
    header, separator, body = current.partition("\n---\n")
    if (not separator or not header.startswith("---\n") or "type: learning-map" not in header.splitlines()
            or body.count(START) != 1 or body.count(END) != 1 or body.index(START) >= body.index(END)
            or START in header or END in header):
        raise ValueError("файл занят или повреждены границы карты")
    return current.partition(START)[0] + block + current.partition(END)[2]


def update(root: Path, *, write: bool = False, missing_only: bool = False) -> list[Path]:
    root = root.expanduser().resolve()
    reviews, issues = scan(root, date.today())
    if issues:
        raise ValueError("\n".join(issues))

    folders = set()
    for branch in TYPES:
        tree = root / "Knowledge" / branch
        folders.add(tree.relative_to(root))
        for path in tree.rglob("*"):
            rel = path.relative_to(root)
            if any(part.startswith(".") for part in rel.parts):
                continue
            if path.is_symlink():
                raise ValueError(f"Символьная ссылка: {rel}")
            if path.is_dir():
                folders.add(rel)

    direct = defaultdict(list)
    children = defaultdict(list)
    errors = defaultdict(list)
    for folder in sorted(folders):
        if folder.parent in folders:
            children[folder.parent].append(folder)
    for item in sorted(reviews, key=lambda x: x.path.casefold()):
        direct[Path(item.path).parent].append(item)
        for theory in item.theories:
            errors[theory].append(item)
    totals = {}
    for folder in sorted(folders, key=lambda p: -len(p.parts)):
        n, checked = len(direct[folder]), sum(bool(r.count) for r in direct[folder])
        for child in children[folder]:
            n += totals[child][0]
            checked += totals[child][1]
        totals[folder] = n, checked

    # Check every collision and broken link before writing even the first file.
    pending = []
    for folder in sorted(folders):
        path = root / folder / MAP_FILE
        if path.exists() and not path.is_file():
            raise ValueError(f"Имя карты занято: {path}")
        old = path.read_text(encoding="utf-8") if path.exists() else None
        section = render(folder, children, direct, totals, errors)
        try:
            new = merge(old, section)
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if old != new and (old is None or not missing_only):
            pending.append((path, old, new))
    if write:
        for path, old, new in pending:
            if path.resolve() != path:
                raise ValueError(f"Изменился путь: {path}")
            if old is None:
                with path.open("x", encoding="utf-8") as f:
                    f.write(new)
            else:
                with NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as f:
                    tmp = Path(f.name)
                    f.write(new)
                try:
                    if path.read_text(encoding="utf-8") != old:
                        raise ValueError(f"Карта изменилась: {path}")
                    tmp.chmod(path.stat().st_mode & 0o777)
                    tmp.replace(path)
                finally:
                    tmp.unlink(missing_ok=True)
            if path.read_text(encoding="utf-8") != new:
                raise OSError(path)
    return [p.relative_to(root) for p, _, _ in pending]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path("~/Obsidian/Main"))
    parser.add_argument("--write", action="store_true", help="Update changed maps. Default: check only.")
    args = parser.parse_args()
    try:
        changed = update(args.vault, write=args.write)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    for path in changed:
        print(path)
    print("Обновлено" if args.write else "Требуют обновления", len(changed))
    return int(bool(changed) and not args.write)


if __name__ == "__main__":
    raise SystemExit(main())
