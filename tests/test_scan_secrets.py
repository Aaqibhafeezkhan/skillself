import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "security-review" / "scripts" / "scan_secrets.py"
SPEC = importlib.util.spec_from_file_location("scan_secrets", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SecretScannerTests(unittest.TestCase):
    def test_text_secret_is_reported_without_revealing_value(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            secret = "AKIA" + "1234567890ABCDEF"
            (root / "settings.py").write_text("AWS_KEY = '" + secret + "'\n", encoding="utf-8")
            findings = MODULE.scan_directory(root)
            self.assertTrue(any("aws-access-key" in item for item in findings))
            self.assertFalse(any(secret in item for item in findings))

    def test_binary_and_git_files_are_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "image.bin").write_bytes(b"\x00AKIA" + b"1234567890ABCDEF")
            git_dir = root / ".git"
            git_dir.mkdir()
            (git_dir / "config").write_text("pass" + "word=complex-" + "secret-value\n", encoding="utf-8")
            self.assertEqual(MODULE.scan_directory(root), [])

    def test_variable_reference_is_not_reported_as_a_secret(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reset.py").write_text("token = tokens.issue(user.id)\n", encoding="utf-8")
            self.assertEqual(MODULE.scan_directory(root), [])

    def test_assignment_and_jwt_rules_are_reported_with_short_masks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            configuration = "api" + "_key = '" + "r4nd0m-secret-value" + "'\n"
            configuration += "access = " + "eyJhbGciOiJIUzI1NiJ9" + "." + "eyJzdWIiOiJ1c2VyIn0" + "." + "c2lnbmF0dXJl\n"
            (root / "service.conf").write_text(configuration, encoding="utf-8")
            findings = MODULE.scan_directory(root)
            self.assertTrue(any("credential-assignment" in item and "prefix=r4nd****" in item for item in findings))
            self.assertTrue(any("jwt-token" in item for item in findings))
            self.assertTrue(all("eyJhbGciOiJIUzI1NiJ9" not in item for item in findings))


if __name__ == "__main__":
    unittest.main()
