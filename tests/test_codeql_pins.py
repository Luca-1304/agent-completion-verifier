"""CodeQL setup and analysis read the same configuration format."""

from pathlib import Path
import re
import unittest


class CodeQLPinTests(unittest.TestCase):
    def test_steps_share_one_pinned_commit(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github" / "workflows" / "codeql.yml").read_text(encoding="utf-8")
        steps = re.findall(
            r"^\s*(?:-\s+)?uses:\s*github/codeql-action/(init|analyze)@([^\s#]+)",
            workflow, flags=re.MULTILINE,
        )
        self.assertEqual([name for name, _ in steps], ["init", "analyze"])
        first, second = (ref for _, ref in steps)
        self.assertRegex(first, r"^[0-9a-f]{40}$")
        self.assertEqual(first, second, "Update init and analyze together")
