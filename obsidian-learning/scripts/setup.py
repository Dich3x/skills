"""Install missing learning resources without changing existing notes."""
import argparse
import hashlib
import json
import re
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / "assets"


def organize(root):
    manifest = json.loads((assets / "main.json").read_text())
    moves = []
    for old, (new, digest) in manifest.items():
        src, dst = root / old, root / new
        for path in (src, dst):
            if path.resolve() != path:
                raise ValueError(path)
        if src.exists() and dst.exists():
            raise FileExistsError(dst)
        current = src if src.exists() else dst
        if hashlib.sha256(current.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Файл изменился: {current}")
        if src.exists():
            moves.append((src, dst))
    src = root / "Untitled.md"
    if src.exists():
        cards = re.findall(r'<!-- CARD:START .*?<!-- CARD:END -->', src.read_text(), re.S)
        decks = {"pathlib": cards[:2], "_core": cards[2:3], "_design": cards[3:]}
        ids = re.findall(r'CARD:START id="([^"]+)"', src.read_text())
        if len(cards) != 4 or len(set(ids)) != 4:
            raise ValueError(src)
        outputs = {root / f"Knowledge/Cards/Python/{key}.md":
                   f"# Python · {key}\n\n" + "\n\n".join(items) + "\n"
                   for key, items in decks.items()}
        for path, content in outputs.items():
            if path.resolve() != path or (path.exists() and path.read_text() != content):
                raise FileExistsError(path)
        for path in root.rglob("*.md"):
            if path == src or path in outputs or path.is_symlink() or any(
                    part.startswith(".") for part in path.relative_to(root).parts):
                continue
            existing = path.read_text()
            if any(f'CARD:START id="{key}"' in existing for key in ids):
                raise ValueError(f"Повтор ID: {path}")
        for path, content in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                with path.open("x", encoding="utf8") as out:
                    out.write(content)
            if path.read_text() != content:
                raise OSError(path)
    for src, dst in moves:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists() or hashlib.sha256(src.read_bytes()).hexdigest() != manifest[
                str(src.relative_to(root))][1]:
            raise ValueError(src)
        src.rename(dst)
        print(src, "→", dst)


def install(root, cleanup=False):
    root = root.expanduser().resolve()
    if not (root / ".obsidian").is_dir():
        raise SystemExit("Expected an existing Obsidian vault")
    files = {
        "Knowledge/База знаний.md": (assets / "index.md").read_text(encoding="utf8"),
        "Templates/learning-error-v2.md": (assets / "error.md").read_text(encoding="utf8"),
        "Templates/learning-skill.md": (assets / "skill.md").read_text(encoding="utf8"),
        "Templates/learning-theory.md": (assets / "theory.md").read_text(encoding="utf8"),
        "Templates/learning-practice.md": (assets / "practice.md").read_text(encoding="utf8"),
    }
    folders = ["Knowledge/Errors", "Knowledge/Skills", "Knowledge/Theory", "Knowledge/Practice", "Knowledge/Cards", "Reviews"]
    for name in [*folders, *files]:
        (root / name).resolve().relative_to(root)
    if cleanup:
        organize(root)
    for name in folders:
        (root / name).mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("x", encoding="utf8") as output:
                output.write(content)
        except FileExistsError:
            if not path.is_file():
                raise
            print("Сохранён существующий файл", path)
            continue
        if path.read_text(encoding="utf8") != content:
            raise OSError(path)
        print("Создан", path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path)
    parser.add_argument("--organize", action="store_true")
    args = parser.parse_args()
    install(args.vault, args.organize)
