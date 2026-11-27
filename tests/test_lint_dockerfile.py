import importlib.util
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "dockerfile-audit" / "scripts" / "lint_dockerfile.py"
SPEC = importlib.util.spec_from_file_location("lint_dockerfile", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class DockerfileLintTests(unittest.TestCase):
    def test_hardened_dockerfile_has_no_findings(self):
        text = "FROM python:3.12-slim\nWORKDIR /srv\nCOPY requirements.txt ./\nRUN pip install -r requirements.txt\nCOPY app/ ./app/\nUSER 10001\nHEALTHCHECK CMD python -c 'print(1)'\n"
        self.assertEqual(MODULE.lint_dockerfile_text(text), [])

    def test_unpinned_base_and_missing_user_are_reported(self):
        findings = MODULE.lint_dockerfile_text("FROM node:latest\nCMD node server.js\n")
        rules = {item[1] for item in findings}
        self.assertIn("unpinned-base", rules)
        self.assertIn("missing-user", rules)
        self.assertIn("missing-healthcheck", rules)

    def test_apt_install_without_cleanup_and_local_add_are_reported(self):
        findings = MODULE.lint_dockerfile_text("FROM debian:12\nRUN apt-get update && apt-get install curl\nADD app.py /srv/app.py\nUSER app\nHEALTHCHECK CMD true\n")
        rules = {item[1] for item in findings}
        self.assertIn("apt-no-recommends", rules)
        self.assertIn("apt-list-cleanup", rules)
        self.assertIn("add-local-file", rules)

    def test_build_stage_user_and_healthcheck_do_not_cover_final_stage(self):
        text = "FROM node:20 AS build\nUSER node\nHEALTHCHECK CMD true\nFROM node:20\nCMD [\"node\", \"server.js\"]\n"
        rules = {item[1] for item in MODULE.lint_dockerfile_text(text)}
        self.assertIn("missing-user", rules)
        self.assertIn("missing-healthcheck", rules)

    def test_root_user_and_disabled_healthcheck_are_reported(self):
        text = "FROM node:20\nUSER root\nHEALTHCHECK NONE\n"
        rules = {item[1] for item in MODULE.lint_dockerfile_text(text)}
        self.assertIn("missing-user", rules)
        self.assertIn("missing-healthcheck", rules)


if __name__ == "__main__":
    unittest.main()
