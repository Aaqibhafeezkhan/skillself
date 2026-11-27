import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "install_skills.py"
SPEC = importlib.util.spec_from_file_location("install_skills", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InstallerTests(unittest.TestCase):
    def make_source(self, directory):
        root = Path(directory) / "source"
        skill = root / "skills" / "pr-review-table"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: pr-review-table\ndescription: Reviews a supplied pull request diff.\n---\n", encoding="utf-8")
        return root

    def test_dry_run_lists_codex_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            actions, errors = MODULE.install_skills(["pr-review-table"], ["codex"], "repo", Path(directory), Path(directory), True, False, source_root=source)
            self.assertFalse(errors)
            self.assertIn("WOULD-INSTALL " + str(Path(directory) / ".agents" / "skills" / "pr-review-table"), actions)

    def test_existing_destination_is_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            destination = Path(directory) / ".agents" / "skills" / "pr-review-table"
            destination.mkdir(parents=True)
            actions, errors = MODULE.install_skills(["pr-review-table"], ["codex"], "repo", Path(directory), Path(directory), True, False, source_root=source)
            self.assertTrue(any("refused existing skill" in error for error in errors))
            self.assertTrue(any(item.startswith("REFUSED ") for item in actions))

    def test_unknown_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            actions, errors = MODULE.install_skills(["unknown-skill"], ["codex"], "repo", Path(directory), Path(directory), True, False, source_root=source)
            self.assertFalse(actions)
            self.assertEqual(errors, ["unknown skill: unknown-skill"])


if __name__ == "__main__":
    unittest.main()
