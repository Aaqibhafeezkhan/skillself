import importlib.util
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "commit-and-dco" / "scripts" / "check_signoff.py"
SPEC = importlib.util.spec_from_file_location("check_signoff", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SignoffTests(unittest.TestCase):
    def init_repo(self, directory):
        subprocess.run(["git", "init", "-q", directory], check=True)
        subprocess.run(["git", "-C", directory, "config", "user.name", "Build Test Author"], check=True)
        subprocess.run(["git", "-C", directory, "config", "user.email", "build-test@example.invalid"], check=True)

    def commit(self, directory, name, message):
        path = Path(directory) / name
        path.write_text(name + "\n", encoding="utf-8")
        subprocess.run(["git", "-C", directory, "add", name], check=True)
        subprocess.run(["git", "-C", directory, "commit", "-q", "-m", message], check=True)

    def test_matching_signoff_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            self.commit(directory, "first.txt", "feat: add first file\n\nSigned-off-by: Build Test Author <build-test@example.invalid>")
            self.assertEqual(MODULE.check_revision_range("HEAD", cwd=directory), [])

    def test_missing_signoff_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            self.commit(directory, "first.txt", "feat: add first file")
            self.assertEqual(len(MODULE.check_revision_range("HEAD", cwd=directory)), 1)

    def test_mismatched_author_email_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            self.commit(directory, "first.txt", "feat: add first file\n\nSigned-off-by: Build Test Author <different@example.invalid>")
            self.assertEqual(len(MODULE.check_revision_range("HEAD", cwd=directory)), 1)

    def test_signoff_in_commit_body_is_not_a_trailer(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            message = "feat: add first file\n\nSigned-off-by: Build Test Author <build-test@example.invalid>\n\nAdditional body text"
            self.commit(directory, "first.txt", message)
            self.assertEqual(len(MODULE.check_revision_range("HEAD", cwd=directory)), 1)


if __name__ == "__main__":
    unittest.main()
