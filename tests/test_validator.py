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
    ACTIVATION_PHRASES = (
        "Review the indexes on this orders table.",
        "Check this slow query plan for missing indexes.",
        "Audit database index changes in this migration.",
        "Which composite index should this lookup use?",
        "Review index selectivity for this reporting query.",
    )
    NEAR_MISSES = (
        "Explain what a B-tree index is.",
        "Write a migration that adds a users table.",
        "Summarize this repository README.",
    )

    def write_trigger_tests(self, skill, activation=5, near_misses=3, heading="## Activation phrases"):
        lines = []
        if heading == "## Should activate":
            lines.extend(["# Trigger tests", ""])
        lines.extend([heading, ""])
        for index in range(activation):
            phrase = self.ACTIVATION_PHRASES[index % len(self.ACTIVATION_PHRASES)]
            lines.append(str(index + 1) + ". \"" + phrase + "\" — activates because it requests index review work.")
        lines.extend(["", "## Near misses", ""])
        for index in range(near_misses):
            phrase = self.NEAR_MISSES[index % len(self.NEAR_MISSES)]
            lines.append(str(index + 1) + ". \"" + phrase + "\" — does not activate because it requests a different task.")
        (skill / "references" / "trigger-tests.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    def make_skill(self, root, name="database-index-review"):
        skill = root / "skills" / name
        (skill / "agents").mkdir(parents=True)
        (skill / "references").mkdir()
        (skill / "SKILL.md").write_text("---\nname: " + name + "\ndescription: Reviews database indexes when a query plan or migration needs a performance check.\n---\n\n## Purpose\nReview query plans.\n", encoding="utf-8")
        (skill / "agents" / "openai.yaml").write_text("interface:\n  display_name: Database Index Review\n  short_description: Reviews database index choices.\n", encoding="utf-8")
        self.write_trigger_tests(skill)
        (skill / "references" / "example-input.md").write_text("# Input\n\nQuery plan for the orders table lookup by customer and date.\n", encoding="utf-8")
        (skill / "references" / "example-output.md").write_text("# Output\n\nAdd a composite index on customer_id and created_at for the orders table.\n", encoding="utf-8")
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


    def test_valid_skill_with_should_activate_heading_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            self.write_trigger_tests(skill, heading="## Should activate")
            self.assertEqual(MODULE.validate_skill_dir(skill), [])

    def test_valid_skill_with_bulleted_trigger_items_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            lines = ["## Activation phrases", ""]
            lines.extend("- \"" + phrase + "\" — activates because it requests index review work." for phrase in self.ACTIVATION_PHRASES)
            lines.extend(["", "## Near misses", ""])
            lines.extend("* \"" + phrase + "\" — does not activate because it requests a different task." for phrase in self.NEAR_MISSES)
            (skill / "references" / "trigger-tests.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
            self.assertEqual(MODULE.validate_skill_dir(skill), [])

    def test_missing_trigger_sections_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            (skill / "references" / "trigger-tests.md").write_text("# Trigger tests\n\nIntroduction only.\n", encoding="utf-8")
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/trigger-tests.md is missing the ## Activation phrases or ## Should activate section", errors)
            self.assertIn("references/trigger-tests.md is missing the ## Near misses section", errors)

    def test_missing_near_misses_section_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            (skill / "references" / "trigger-tests.md").write_text("## Activation phrases\n\n1. \"Review this query plan.\" — requests review.\n", encoding="utf-8")
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/trigger-tests.md needs at least 5 activation phrases, found 1", errors)
            self.assertIn("references/trigger-tests.md is missing the ## Near misses section", errors)

    def test_insufficient_activation_phrases_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            self.write_trigger_tests(skill, activation=4)
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/trigger-tests.md needs at least 5 activation phrases, found 4", errors)
            self.assertFalse(any("near misses" in item for item in errors))

    def test_insufficient_near_misses_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            self.write_trigger_tests(skill, near_misses=2)
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/trigger-tests.md needs at least 3 near misses, found 2", errors)
            self.assertFalse(any("activation phrases" in item for item in errors))

    def test_blank_trigger_items_do_not_count(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            self.write_trigger_tests(skill, activation=4)
            path = skill / "references" / "trigger-tests.md"
            text = path.read_text(encoding="utf-8").replace("## Near misses", "5. —\n6.    \n\n## Near misses")
            path.write_text(text, encoding="utf-8")
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/trigger-tests.md needs at least 5 activation phrases, found 4", errors)

    def test_empty_example_input_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            (skill / "references" / "example-input.md").write_text("", encoding="utf-8")
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/example-input.md has no substantive example input", errors)

    def test_heading_only_example_output_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            (skill / "references" / "example-output.md").write_text("# Output\n\n```\n```\n", encoding="utf-8")
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/example-output.md has no substantive example output", errors)

    def test_short_placeholder_example_input_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = self.make_skill(Path(directory))
            (skill / "references" / "example-input.md").write_text("# Input\n\nTBD\n", encoding="utf-8")
            errors = MODULE.validate_skill_dir(skill)
            self.assertIn("references/example-input.md has no substantive example input", errors)

    def test_repository_report_pairs_skill_name_with_reference_error(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = self.make_skill(root, "pr-review-table")
            self.write_trigger_tests(skill, activation=4)
            self.make_catalogue(root, [self.catalogue_row("pr-review-table")])
            errors = [
                error
                for name, items in MODULE.validate_repository(root, skills_so_far=True)
                if name == "pr-review-table"
                for error in items
            ]
            self.assertIn("references/trigger-tests.md needs at least 5 activation phrases, found 4", errors)


if __name__ == "__main__":
    unittest.main()
