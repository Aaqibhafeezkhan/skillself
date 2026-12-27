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

    def catalogue_row(self, name, target=None):
        target = target or "skills/" + name + "/"
        return "| `" + name + "` | Review | Reviews indexes. | [skills/" + name + "](" + target + ") |"

    def make_catalogue(self, root, rows, folders=()):
        for name in folders:
            (root / "skills" / name).mkdir(parents=True)
        lines = ["## Skill catalog", "", "| name | category | description | folder |", "|---|---|---|---|"]
        lines.extend(rows)
        lines.extend(["", "## Install", ""])
        (root / "README.md").write_text("\n".join(lines), encoding="utf-8")

    def test_correct_catalogue_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_catalogue(root, [self.catalogue_row("database-index-review")], ["database-index-review"])
            self.assertEqual(MODULE.validate_readme_catalogue(root, {"database-index-review"}), [])

    def test_missing_catalogue_entry_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_catalogue(root, [self.catalogue_row("database-index-review")], ["database-index-review", "query-plan-review"])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review", "query-plan-review"})
            self.assertIn("missing catalogue entry for skill: query-plan-review", errors)

    def test_duplicate_catalogue_entry_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            row = self.catalogue_row("database-index-review")
            self.make_catalogue(root, [row, row], ["database-index-review"])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"})
            self.assertIn("duplicate catalogue entry for skill: database-index-review", errors)

    def test_catalogue_link_to_non_existent_folder_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_catalogue(root, [self.catalogue_row("database-index-review")])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"})
            self.assertTrue(any("links to non-existent folder" in item for item in errors))

    def test_catalogue_link_to_wrong_folder_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_catalogue(root, [self.catalogue_row("database-index-review", "skills/query-plan-review/")], ["database-index-review", "query-plan-review"])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"}, {"database-index-review"})
            self.assertTrue(any("must link to skills/database-index-review/" in item for item in errors))

    def test_unlisted_skill_folder_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_catalogue(root, [self.catalogue_row("database-index-review")], ["database-index-review", "query-plan-review"])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"}, {"database-index-review", "query-plan-review"})
            self.assertIn("unlisted skill folder: query-plan-review", errors)

    def test_stale_catalogue_entry_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rows = [self.catalogue_row("database-index-review"), self.catalogue_row("retired-review")]
            self.make_catalogue(root, rows, ["database-index-review"])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"}, {"database-index-review"})
            self.assertIn("stale catalogue entry for unknown skill: retired-review", errors)

    def test_malformed_catalogue_entry_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_catalogue(root, ["| database-index-review | Review | Reviews indexes. | skills/database-index-review |"], ["database-index-review"])
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"})
            self.assertTrue(any(item.startswith("malformed catalogue entry:") for item in errors))

    def test_missing_catalogue_section_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("## Install\n", encoding="utf-8")
            errors = MODULE.validate_readme_catalogue(root, {"database-index-review"})
            self.assertIn("missing Skill catalog section in README.md", errors)

    def test_missing_readme_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = MODULE.validate_readme_catalogue(Path(directory), {"database-index-review"})
            self.assertEqual(errors, ["missing README.md"])

    def test_extra_frontmatter_key_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            path = skill / "SKILL.md"
            path.write_text("---\nname: database-index-review\ndescription: Reviews indexes.\nversion: 1\n---\n", encoding="utf-8")
            self.assertTrue(any("exactly name and description" in item for item in MODULE.validate_skill_dir(skill)))


if __name__ == "__main__":
    unittest.main()
