"""Run with python3 -m unittest discover -s obsidian-learning/scripts."""
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from review import RULES, assess, scan, schedule
from setup import install

TODAY = date(2026, 2, 1)
TOPIC = "Knowledge/Theory/Python/Основы/Словари/Ключи"
ERROR = "Knowledge/Errors/Python/Основы/Словари/Выбор ключа.md"
CONFIG = (Path(__file__).resolve().parents[1] / "assets/rules.md").read_text(encoding="utf-8")


def note(history="", *, error=False, start="2026-01-01", help_level="H0"):
    kind = "learning-error" if error else "learning-theory"
    help_field = f"help: {help_level}\n" if error else ""
    link = f"Теория — [[{TOPIC}|Ключи]]" if error else ""
    return (f"---\ntype: {kind}\ndate: {start}\n{help_field}---\n# Пример\n{link}\n"
            f"- 2000-01-01\n\n## История повторений\n{history}")


class ScheduleTest(unittest.TestCase):
    def read(self, history="", error=False, config=CONFIG, **kwargs):
        return assess(ERROR if error else TOPIC + ".md", note(history, error=error, **kwargs),
                      schedule(config), {TOPIC}, TODAY)

    def test_initial_and_undated(self):
        for error in (True, False):
            item = self.read(error=error)
            self.assertEqual((item.due, item.count, item.last), (date(2026, 1, 2), 0, None))
            self.assertIsNone(self.read(error=error, start="").due)

    def test_late_review_anchors_on_actual_day(self):
        item = self.read("- 2026-01-07\n- 2026-01-18")
        self.assertEqual((item.count, item.last, item.due), (2, date(2026, 1, 18), date(2026, 1, 25)))

    def test_maximum_interval_and_edit(self):
        config = CONFIG.replace("1, 3, 7, 14, 30, 60", "2, 5", 1)
        self.assertEqual(self.read("- 2026-01-04\n- 2026-01-10", config=config).due, date(2026, 1, 15))
        self.assertEqual(self.read(error=True, config=config).due, date(2026, 1, 2))

    def test_support_threshold_and_recovery(self):
        for hint, day in (("H0", 10), ("H1", 10), ("H2", 4), ("H3", 4), ("H4", 4)):
            with self.subTest(hint=hint):
                item = self.read(f"- 2026-01-02 H0\n- 2026-01-03 {hint}", True)
                self.assertEqual((item.count, item.due), (2, date(2026, 1, day)))
        item = self.read("- 2026-01-02 H2\n- 2026-01-03 H0", True)
        self.assertEqual(item.due, date(2026, 1, 6))

    def test_agent_does_not_count(self):
        self.assertEqual(self.read(error=True, help_level="агент").count, 0)
        item = self.read("- 2026-01-03 H0\n- 2026-01-08 агент !", True)
        self.assertEqual((item.count, item.last), (1, date(2026, 1, 3)))
        self.assertEqual((item.fixed, item.due), (date(2026, 1, 8), date(2026, 1, 9)))

    def test_recurring_mistake_resets_but_counts(self):
        item = self.read("- 2026-01-03 H1 !", True)
        self.assertEqual((item.count, item.fixed, item.due), (1, item.last, date(2026, 1, 4)))

    def test_reject_ambiguous_evidence(self):
        for entry in ("- 2026-01-01", "- 2026-02-02", "- 2026-01-02 H1",
                      "- 2026-01-03\n- 2026-01-03", "- 2026-01-32"):
            with self.subTest(entry=entry), self.assertRaises(ValueError):
                self.read(entry)
        for entry in ("- 2026-01-02", "- 2026-01-02 H5", "- 2026-01-02 агент"):
            with self.subTest(entry=entry), self.assertRaises(ValueError):
                self.read(entry, True)

    def test_invalid_rules(self):
        for config in ("", CONFIG + CONFIG, CONFIG.replace("1, 3", "0, 3"),
                       CONFIG.replace("| H2 |", "| H9 |")):
            with self.assertRaises(ValueError):
                schedule(config)

    def test_install_scan_and_link_integrity(self):
        with TemporaryDirectory() as folder, redirect_stdout(StringIO()):
            root = Path(folder).resolve()
            (root / ".obsidian").mkdir()
            install(root)
            modified = CONFIG.replace("| H2 |", "| нет |")
            (root / RULES).write_text(modified, encoding="utf-8")
            install(root)
            self.assertEqual((root / RULES).read_text(encoding="utf-8"), modified)
            target = root / ERROR
            target.parent.mkdir(parents=True)
            target.write_text(note("- 2026-01-03 H2", error=True), encoding="utf-8")
            self.assertTrue(scan(root, TODAY)[1])
            theory = root / (TOPIC + ".md")
            theory.parent.mkdir(parents=True)
            theory.write_text(note(), encoding="utf-8")
            results, issues = scan(root, TODAY)
            self.assertFalse(issues)
            self.assertEqual([x.due for x in results], [date(2026, 1, 2), date(2026, 1, 6)])
            self.assertFalse(any((root / p).exists() for p in
                                 ("Knowledge/Skills", "Knowledge/Practice", "Journal", "Reviews")))


if __name__ == "__main__":
    unittest.main()
