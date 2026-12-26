"""Integration tests for the map writer, schedule and setup on temporary vaults."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from maps import END, MAP_FILE, START, update
from review import scan
from setup import install
from test_review import ERROR, TODAY, TOPIC, note


class MapTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        (self.root / ".obsidian").mkdir()
        self.theory = self.root / (TOPIC + ".md")
        self.error = self.root / ERROR
        self.top = self.root / "Knowledge/Theory" / MAP_FILE
        with redirect_stdout(StringIO()):
            install(self.root)

    def add(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def get_map(self, path):
        return (path / MAP_FILE).read_text(encoding="utf-8")

    def test_setup_creates_empty_roots_and_ignores_other_trees(self):
        self.assertEqual(len(list(self.root.rglob(MAP_FILE))), 2)
        self.assertIn("Пока нет", self.get_map(self.top.parent))
        empty = self.top.parent / "Empty"
        empty.mkdir()
        (self.root / "Knowledge/Cards").mkdir()
        (self.top.parent / ".private").mkdir()
        self.assertEqual(update(self.root), [self.top.relative_to(self.root),
                                            (empty / MAP_FILE).relative_to(self.root)])
        self.assertFalse((empty / MAP_FILE).exists())
        update(self.root, write=True)
        self.assertEqual(len(list(self.root.rglob(MAP_FILE))), 3)
        self.assertEqual(scan(self.root, TODAY), ([], []))

    def test_nested_links_summaries_and_review_isolation(self):
        self.add(self.theory, note().replace("type:", 'summary: "Типы ключей"\ntype:'))
        self.add(self.error, note(error=True, help_level="агент"))
        self.assertEqual(len(update(self.root, write=True)), 8)
        text = self.get_map(self.theory.parent)
        self.assertIn("Типы ключей", text)
        self.assertIn(f"[[{ERROR[:-3]}|", text)
        self.assertIn("исправил агент", text)
        self.assertIn(f"[[{ERROR[:-3]}|", self.get_map(self.root / "Knowledge/Errors"))
        self.assertIn("Knowledge/Errors/Python/Основы/Словари/_Карта тем|", text)
        self.assertIn(f"[[{TOPIC}|", self.get_map(self.error.parent))
        self.assertIn(f"[[{TOPIC}|", self.get_map(self.theory.parents[1]))
        self.assertIn("Knowledge/Theory/Python/_Карта тем|", self.get_map(self.top.parent))
        self.assertEqual(update(self.root, write=True), [])
        records, issues = scan(self.root, TODAY)
        self.assertFalse(issues)
        self.assertEqual([r.count for r in records], [0, 0])

    def test_recorded_check_updates_reverse_links_and_ancestors(self):
        self.add(self.theory, note("- 2026-01-03"))
        self.add(self.error, note(error=True))
        update(self.root, write=True)
        self.add(self.error, note("- 2026-01-02 H0\n- 2026-01-03 H3 !", error=True))
        changed = update(self.root)
        self.assertNotIn(self.top.relative_to(self.root), changed)
        self.assertEqual(changed, update(self.root, write=True))
        text = self.get_map(self.theory.parent)
        self.assertIn("повторений 2, последнее 2026-01-03", text)
        self.assertIn("помощь H3", text)
        self.assertIn("исправление 2026-01-03", text)
        self.assertIn("С повторениями **1**", self.get_map(self.root / "Knowledge/Errors"))

    def test_manual_text_survives_moves_and_removals(self):
        self.add(self.theory, note())
        update(self.root, write=True)
        folder = self.theory.parent
        content = self.get_map(folder).replace(START, "Введение\n" + START)
        content = content.replace("type:", "tags: [learning]\ntype:") + "\nМои пометки\n"
        self.add(folder / MAP_FILE, content)
        self.assertEqual(update(self.root), [])
        new = self.theory.rename(self.theory.with_name("A.B.md"))
        update(self.root, write=True)
        text = self.get_map(folder)
        for key in ["tags: [learning]", "Введение", "Мои пометки", "A.B|A.B"]:
            self.assertIn(key, text)
        self.assertNotIn(TOPIC, text)
        new.unlink()
        update(self.root, write=True)
        self.assertNotIn("A.B", self.get_map(folder))
        self.assertIn("Пока нет", self.get_map(self.top.parent))

    def test_error_links_use_actual_targets_across_folders(self):
        self.add(self.theory, note())
        other = self.root / "Knowledge/Theory/Other.md"
        self.add(other, note())
        self.add(self.error, note(error=True).replace("## История", "[[Knowledge/Theory/Other.md]]\n## История"))
        update(self.root, write=True)
        self.assertIn(ERROR[:-3], self.get_map(self.top.parent))
        self.assertIn(ERROR[:-3], self.get_map(self.theory.parent))
        self.assertIn("Other|Other", self.get_map(self.error.parent))

    def test_invalid_target_or_reserved_name_stops_before_writes(self):
        for target in ("Knowledge/Theory/Missing", "Knowledge/Theory/" + Path(MAP_FILE).stem):
            self.add(self.error, note(error=True).replace(TOPIC, target))
            with self.assertRaises(ValueError):
                update(self.root, write=True)
            self.assertFalse((self.error.parent / MAP_FILE).exists())

    def test_collisions_and_invalid_markers_do_not_overwrite(self):
        self.add(self.theory, note())
        path = self.theory.parent / MAP_FILE
        before = self.top.read_bytes()
        for value in ("personal note", "duplicate " + START + START + END, self.get_map(self.top.parent).replace(END, "")):
            self.add(path, value)
            with self.assertRaises(ValueError):
                update(self.root, write=True)
            self.assertEqual(self.top.read_bytes(), before)
            self.assertEqual(self.get_map(self.theory.parent), value)

    def test_symlink_and_invalid_summary_are_rejected(self):
        self.add(self.theory, note().replace("type:", 'summary: "[[missing]]"\ntype:'))
        with self.assertRaises(ValueError):
            update(self.root, write=True)
        self.add(self.theory, note())
        (self.theory.parent / MAP_FILE).symlink_to(self.top)
        with self.assertRaises(ValueError):
            update(self.root, write=True)
        self.assertIn("Пока нет", self.get_map(self.top.parent))

    def test_large_leaf_keeps_all_topics_and_parent_preview_is_short(self):
        for index in range(10):
            self.add(self.theory.with_name(f"Topic {index}.md"), note())
        update(self.root, write=True)
        self.assertIn("Topic 9", self.get_map(self.theory.parent))
        parent = self.get_map(self.theory.parents[1])
        self.assertIn("ещё 5", parent)
        self.assertNotIn("Topic 9", parent)
        self.assertIn("Заметок в разделе **10**", self.get_map(self.top.parent))


if __name__ == "__main__":
    unittest.main()
