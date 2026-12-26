"""Install missing learning templates and views in an existing Obsidian vault."""
import argparse
from pathlib import Path

from maps import update

ASSETS = Path(__file__).resolve().parents[1] / "assets"
FILES = {
    "Knowledge/База знаний.md": "index.md",
    "Knowledge/Повторения.md": "table.md",
    "Knowledge/Правила повторений.md": "rules.md",
    "Templates/learning-error.md": "error.md",
    "Templates/learning-theory.md": "theory.md",
}


def install(root: Path) -> None:
    root = root.expanduser().resolve()
    if not (root / ".obsidian").is_dir():
        raise ValueError(f"Нет .obsidian в {root}")
    folders = ["Knowledge/Theory", "Knowledge/Errors"]
    for name in [*folders, *FILES]:
        path = root / name
        if path.resolve() != path:
            raise ValueError(f"Символьная ссылка в пути {path}")
    for name in folders:
        (root / name).mkdir(parents=True, exist_ok=True)
    for name, template in FILES.items():
        path = root / name
        content = (ASSETS / template).read_bytes()
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("xb") as file:
                file.write(content)
        except FileExistsError:
            if not path.is_file():
                raise
            print("Без изменений", path)
            continue
        if path.read_bytes() != content:
            raise OSError(path)
        print("Создан", path)

    for path in update(root, write=True, missing_only=True):
        print("Создан", path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path)
    install(parser.parse_args().vault)
