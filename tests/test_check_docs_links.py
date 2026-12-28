import tempfile
import unittest
from pathlib import Path

from scripts.check_docs_links import check_links


class DocsLinkTests(unittest.TestCase):
    def test_valid_relative_link_and_anchor(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir()
            (root / "README.md").write_text("[Guide](docs/guide.md#setup)\n", encoding="utf-8")
            (docs / "guide.md").write_text("# Guide\n\n## Setup\n", encoding="utf-8")
            self.assertEqual(check_links(root), [])

    def test_missing_target_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("[Missing](docs/missing.md)\n", encoding="utf-8")
            self.assertTrue(any("missing link target" in error for error in check_links(root)))

    def test_missing_anchor_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir()
            (root / "README.md").write_text("[Guide](docs/guide.md#unknown)\n", encoding="utf-8")
            (docs / "guide.md").write_text("# Guide\n", encoding="utf-8")
            self.assertTrue(any("missing anchor" in error for error in check_links(root)))


if __name__ == "__main__":
    unittest.main()
