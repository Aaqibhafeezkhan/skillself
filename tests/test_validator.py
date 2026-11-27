import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_skills.py"
SPEC = importlib.util.spec_from_file_location("validate_skills", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ValidatorTests(unittest.TestCase):
    def make_skill(self, root):
        skill = root / "skills" / "database-index-review"
        (skill / "agents").mkdir(parents=True)
        (skill / "references").mkdir()
        (skill / "SKILL.md").write_text("---\nname: database-index-review\ndescription: Reviews database indexes when a query plan or migration needs a performance check.\n---\n\n## Purpose\nReview query plans.\n", encoding="utf-8")
        (skill / "agents" / "openai.yaml").write_text("interface:\n  display_name: Database Index Review\n  short_description: Reviews database index choices.\n", encoding="utf-8")
        for name in ("trigger-tests.md", "example-input.md", "example-output.md"):
            (skill / "references" / name).write_text("Reference content.\n", encoding="utf-8")
        return skill

    def test_valid_skill_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            self.assertEqual(MODULE.validate_skill_dir(skill), [])

    def test_missing_skill_file_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "skills" / "database-index-review"
            skill.mkdir(parents=True)
            self.assertIn("missing SKILL.md", MODULE.validate_skill_dir(skill))

    def test_extra_frontmatter_key_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            path = skill / "SKILL.md"
            path.write_text("---\nname: database-index-review\ndescription: Reviews indexes.\nversion: 1\n---\n", encoding="utf-8")
            self.assertTrue(any("exactly name and description" in item for item in MODULE.validate_skill_dir(skill)))


if __name__ == "__main__":
    unittest.main()
