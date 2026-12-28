import importlib.util
import subprocess
import sys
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
        subprocess.run(["git", "init", "-q", "-b", "main", directory], check=True)
        subprocess.run(["git", "-C", directory, "config", "user.name", "Build Test Author"], check=True)
        subprocess.run(["git", "-C", directory, "config", "user.email", "build-test@example.invalid"], check=True)

    def commit(self, directory, name, message):
        path = Path(directory) / name
        path.write_text(name + "\n", encoding="utf-8")
        subprocess.run(["git", "-C", directory, "add", name], check=True)
        subprocess.run(["git", "-C", directory, "commit", "-q", "-m", message], check=True)

    def signed_message(self, subject):
        return f"{subject}\n\nSigned-off-by: Build Test Author <build-test@example.invalid>"

    def test_matching_signoff_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            self.commit(directory, "first.txt", self.signed_message("feat: add first file"))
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

    def test_every_commit_in_range_is_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            self.commit(directory, "base.txt", self.signed_message("chore: base"))
            base = subprocess.run(["git", "-C", directory, "rev-parse", "HEAD"], check=True, text=True, capture_output=True).stdout.strip()
            self.commit(directory, "signed.txt", self.signed_message("feat: signed"))
            self.commit(directory, "unsigned.txt", "feat: unsigned")
            failures = MODULE.check_revision_range(f"{base}..HEAD", cwd=directory)
            self.assertEqual(len(failures), 1)

    def test_merge_commit_is_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            self.init_repo(directory)
            self.commit(directory, "base.txt", self.signed_message("chore: base"))
            base = subprocess.run(["git", "-C", directory, "rev-parse", "HEAD"], check=True, text=True, capture_output=True).stdout.strip()
            subprocess.run(["git", "-C", directory, "checkout", "-q", "-b", "feature"], check=True, cwd=directory)
            self.commit(directory, "feature.txt", self.signed_message("feat: feature"))
            subprocess.run(["git", "-C", directory, "checkout", "-q", "main"], check=True, cwd=directory)
            self.commit(directory, "main.txt", self.signed_message("feat: main"))
            merge = subprocess.run(["git", "-C", directory, "merge", "--no-ff", "-q", "feature"], text=True, capture_output=True)
            self.assertEqual(merge.returncode, 0, merge.stderr)
            failures = MODULE.check_revision_range(f"{base}..HEAD", cwd=directory)
            self.assertEqual(len(failures), 1)


if __name__ == "__main__":
    unittest.main()
