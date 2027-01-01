import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "install_skills.py"
SPEC = importlib.util.spec_from_file_location("install_skills", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InstallerTests(unittest.TestCase):
    def make_source(self, directory, skill_names=("pr-review-table",)):
        root = Path(directory) / "source"
        for name in skill_names:
            skill = root / "skills" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: Reviews a supplied pull request diff.\n---\n",
                encoding="utf-8",
            )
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




    def test_both_targets_preflight_codex_only_conflict(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            codex = Path(directory) / ".agents" / "skills" / "pr-review-table"
            codex.mkdir(parents=True)
            (codex / "existing.txt").write_text("keep", encoding="utf-8")

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex", "claude"], "repo",
                Path(directory), Path(directory), False, False, source_root=source,
            )

            claude = Path(directory) / ".claude" / "skills" / "pr-review-table"
            self.assertEqual(len(errors), 1)
            self.assertIn(str(codex), errors[0])
            self.assertEqual(actions, ["REFUSED " + str(codex)])
            self.assertTrue((codex / "existing.txt").exists())
            self.assertFalse(claude.exists())

    def test_both_targets_preflight_claude_only_conflict(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            claude = Path(directory) / ".claude" / "skills" / "pr-review-table"
            claude.mkdir(parents=True)
            (claude / "existing.txt").write_text("keep", encoding="utf-8")

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex", "claude"], "repo",
                Path(directory), Path(directory), False, False, source_root=source,
            )

            codex = Path(directory) / ".agents" / "skills" / "pr-review-table"
            self.assertEqual(len(errors), 1)
            self.assertIn(str(claude), errors[0])
            self.assertEqual(actions, ["REFUSED " + str(claude)])
            self.assertTrue((claude / "existing.txt").exists())
            self.assertFalse(codex.exists())

    def test_both_targets_report_every_conflict_before_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            codex = Path(directory) / ".agents" / "skills" / "pr-review-table"
            claude = Path(directory) / ".claude" / "skills" / "pr-review-table"
            codex.mkdir(parents=True)
            claude.mkdir(parents=True)

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex", "claude"], "repo",
                Path(directory), Path(directory), False, False, source_root=source,
            )

            self.assertEqual(len(errors), 2)
            self.assertIn(str(codex), errors[0])
            self.assertIn(str(claude), errors[1])
            self.assertEqual(actions, ["REFUSED " + str(codex), "REFUSED " + str(claude)])

    def test_clean_both_target_install_writes_to_both_destinations(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex", "claude"], "repo",
                Path(directory), Path(directory), False, False, source_root=source,
            )

            self.assertFalse(errors)
            self.assertEqual(len(actions), 2)
            self.assertEqual(
                (Path(directory) / ".agents" / "skills" / "pr-review-table" / "SKILL.md").read_text(encoding="utf-8"),
                (source / "skills" / "pr-review-table" / "SKILL.md").read_text(encoding="utf-8"),
            )
            self.assertTrue((Path(directory) / ".claude" / "skills" / "pr-review-table" / "SKILL.md").exists())

    def test_force_replaces_existing_both_target_destinations(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            for parent in [".agents", ".claude"]:
                destination = Path(directory) / parent / "skills" / "pr-review-table"
                destination.mkdir(parents=True)
                (destination / "old.txt").write_text("old", encoding="utf-8")

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex", "claude"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertFalse(errors)
            self.assertEqual(len(actions), 2)
            for parent in [".agents", ".claude"]:
                destination = Path(directory) / parent / "skills" / "pr-review-table"
                self.assertFalse((destination / "old.txt").exists())
                self.assertTrue((destination / "SKILL.md").exists())

    def test_single_target_keeps_existing_partial_install_behavior(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory, ("pr-review-table", "natural-writing"))
            conflict = Path(directory) / ".agents" / "skills" / "pr-review-table"
            conflict.mkdir(parents=True)
            (conflict / "existing.txt").write_text("keep", encoding="utf-8")

            actions, errors = MODULE.install_skills(
                ["pr-review-table", "natural-writing"], ["codex"], "repo",
                Path(directory), Path(directory), False, False, source_root=source,
            )

            installed = Path(directory) / ".agents" / "skills" / "natural-writing"
            self.assertEqual(len(errors), 1)
            self.assertEqual(actions[0], "REFUSED " + str(conflict))
            self.assertEqual(actions[1], "INSTALLED " + str(installed))
            self.assertTrue((conflict / "existing.txt").exists())
            self.assertTrue((installed / "SKILL.md").exists())

    def make_existing(self, directory, parent=".agents"):
        destination = Path(directory) / parent / "skills" / "pr-review-table"
        destination.mkdir(parents=True)
        (destination / "old.txt").write_text("old", encoding="utf-8")
        return destination

    def force_install(self, directory, targets):
        source = self.make_source(directory)
        return MODULE.install_skills(
            ["pr-review-table"], targets, "repo",
            Path(directory), Path(directory), False, True, source_root=source,
        )

    def test_replacement_leaves_only_the_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            destination = self.make_existing(directory)
            _, errors = self.force_install(directory, ["codex"])
            self.assertFalse(errors)
            self.assertEqual([path.name for path in destination.iterdir()], ["SKILL.md"])
            self.assertEqual(list(destination.parent.iterdir()), [destination])

    def test_copy_failure_keeps_previous_skill_and_other_target_installs(self):
        copytree = MODULE.shutil.copytree

        def fail_for_codex(source, target):
            copytree(source, target)
            if ".agents" in Path(target).parts:
                raise OSError("disk full")

        with tempfile.TemporaryDirectory() as directory:
            codex = self.make_existing(directory)
            claude = self.make_existing(directory, ".claude")
            with mock.patch.object(MODULE.shutil, "copytree", side_effect=fail_for_codex):
                actions, errors = self.force_install(directory, ["codex", "claude"])
            self.assertEqual(actions, ["FAILED " + str(codex), "INSTALLED " + str(claude)])
            self.assertEqual(errors, ["install failed for " + str(codex) + ": disk full"])
            self.assertEqual([path.name for path in codex.iterdir()], ["old.txt"])
            self.assertEqual([path.name for path in claude.iterdir()], ["SKILL.md"])
            self.assertEqual(list(codex.parent.iterdir()), [codex])
            self.assertEqual(list(claude.parent.iterdir()), [claude])

    def test_copy_failure_of_a_new_skill_leaves_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            with mock.patch.object(MODULE.shutil, "copytree", side_effect=OSError("disk full")):
                _, errors = self.force_install(directory, ["codex"])
            self.assertEqual(len(errors), 1)
            self.assertEqual(list((Path(directory) / ".agents" / "skills").iterdir()), [])

    def test_swap_failure_restores_previous_skill(self):
        rename = Path.rename

        def fail_for_staged(path, target):
            if path.name == "staged":
                raise OSError("access denied")
            return rename(path, target)

        with tempfile.TemporaryDirectory() as directory:
            destination = self.make_existing(directory)
            with mock.patch.object(Path, "rename", fail_for_staged):
                actions, errors = self.force_install(directory, ["codex"])
            self.assertEqual(actions, ["FAILED " + str(destination)])
            self.assertIn("access denied", errors[0])
            self.assertEqual([path.name for path in destination.iterdir()], ["old.txt"])
            self.assertEqual(list(destination.parent.iterdir()), [destination])

    def test_failed_restore_keeps_and_reports_previous_skill(self):
        rename = Path.rename

        def fail_in_workspace(path, target):
            if path.name in {"staged", "previous"}:
                raise OSError("access denied")
            return rename(path, target)

        with tempfile.TemporaryDirectory() as directory:
            destination = self.make_existing(directory)
            with mock.patch.object(Path, "rename", fail_in_workspace):
                _, errors = self.force_install(directory, ["codex"])
            kept = Path(errors[0].split("previous skill kept at ")[1])
            self.assertFalse(destination.exists())
            self.assertEqual((kept / "old.txt").read_text(encoding="utf-8"), "old")


    def test_dangling_symlink_destinations_are_never_replaced(self):
        for force in (False, True):
            with self.subTest(force=force), tempfile.TemporaryDirectory() as directory:
                source = self.make_source(directory)
                destination = Path(directory) / ".agents" / "skills" / "pr-review-table"
                destination.parent.mkdir(parents=True)
                missing_target = Path(directory) / "missing-skill-target"
                destination.symlink_to(missing_target, target_is_directory=True)

                actions, errors = MODULE.install_skills(
                    ["pr-review-table"], ["codex"], "repo",
                    Path(directory), Path(directory), False, force, source_root=source,
                )

                self.assertTrue(destination.is_symlink())
                self.assertFalse(missing_target.exists())
                self.assertEqual(list(destination.parent.iterdir()), [destination])
                if force:
                    self.assertEqual(actions, ["FAILED " + str(destination)])
                    self.assertEqual(
                        errors,
                        ["install failed for " + str(destination) + ": existing path is not a regular directory"],
                    )
                else:
                    self.assertEqual(actions, ["REFUSED " + str(destination)])
                    self.assertEqual(errors, ["refused existing skill: " + str(destination)])

    def assert_existing_preserved(self, destination):
        self.assertEqual([path.name for path in destination.iterdir()], ["old.txt"])
        self.assertEqual((destination / "old.txt").read_text(encoding="utf-8"), "old")
        self.assertEqual(list(destination.parent.iterdir()), [destination])

    def test_external_file_symlink_is_rejected_and_preserves_existing_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            destination = self.make_existing(directory)
            skill = source / "skills" / "pr-review-table"
            references = skill / "references"
            references.mkdir()
            outside = Path(directory) / "private-notes.txt"
            outside.write_text("outside content", encoding="utf-8")
            link = references / "stolen.txt"
            link.symlink_to(Path(os.path.relpath(outside, references)))

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertEqual(actions, ["FAILED " + str(destination)])
            self.assertEqual(len(errors), 1)
            self.assertIn("source symlink", errors[0])
            self.assertIn(str(Path("references") / "stolen.txt"), errors[0])
            self.assert_existing_preserved(destination)

    def test_internal_file_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            destination = self.make_existing(directory)
            skill = source / "skills" / "pr-review-table"
            (skill / "skill-copy.md").symlink_to("SKILL.md")

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertEqual(actions, ["FAILED " + str(destination)])
            self.assertEqual(len(errors), 1)
            self.assertIn("source symlink", errors[0])
            self.assertIn("skill-copy.md", errors[0])
            self.assert_existing_preserved(destination)

    def test_dangling_source_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            destination = self.make_existing(directory)
            skill = source / "skills" / "pr-review-table"
            (skill / "missing-link").symlink_to("../missing-target")

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertEqual(actions, ["FAILED " + str(destination)])
            self.assertEqual(len(errors), 1)
            self.assertIn("source symlink", errors[0])
            self.assertIn("missing-link", errors[0])
            self.assert_existing_preserved(destination)

    def test_external_directory_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            destination = self.make_existing(directory)
            skill = source / "skills" / "pr-review-table"
            outside_dir = Path(directory) / "outside-dir"
            outside_dir.mkdir()
            (outside_dir / "notes.txt").write_text("outside notes", encoding="utf-8")
            (skill / "linked-dir").symlink_to(Path(os.path.relpath(outside_dir, skill)), target_is_directory=True)

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertEqual(actions, ["FAILED " + str(destination)])
            self.assertEqual(len(errors), 1)
            self.assertIn("source symlink", errors[0])
            self.assertIn("linked-dir", errors[0])
            self.assert_existing_preserved(destination)

    def test_internal_directory_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            destination = self.make_existing(directory)
            skill = source / "skills" / "pr-review-table"
            references = skill / "references"
            references.mkdir()
            (references / "guide.md").write_text("guide", encoding="utf-8")
            (skill / "internal-dir").symlink_to("references", target_is_directory=True)

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertEqual(actions, ["FAILED " + str(destination)])
            self.assertEqual(len(errors), 1)
            self.assertIn("source symlink", errors[0])
            self.assertIn("internal-dir", errors[0])
            self.assert_existing_preserved(destination)

    def test_source_symlinks_change_no_existing_target_installation(self):
        with tempfile.TemporaryDirectory() as directory:
            source = self.make_source(directory)
            codex = self.make_existing(directory, ".agents")
            claude = self.make_existing(directory, ".claude")
            skill = source / "skills" / "pr-review-table"
            outside = Path(directory) / "outside.txt"
            outside.write_text("outside", encoding="utf-8")
            (skill / "outside-link.txt").symlink_to(outside)

            actions, errors = MODULE.install_skills(
                ["pr-review-table"], ["codex", "claude"], "repo",
                Path(directory), Path(directory), False, True, source_root=source,
            )

            self.assertEqual(actions, ["FAILED " + str(codex), "FAILED " + str(claude)])
            self.assertEqual(len(errors), 2)
            self.assertIn("source symlink", errors[0])
            self.assertIn("source symlink", errors[1])
            self.assertIn("outside-link.txt", errors[0])
            self.assertIn("outside-link.txt", errors[1])
            self.assert_existing_preserved(codex)
            self.assert_existing_preserved(claude)


if __name__ == "__main__":
    unittest.main()
