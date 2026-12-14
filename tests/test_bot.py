import unittest
from unittest.mock import patch, MagicMock
from src.pr_analyzer import build_pr_prompt, format_pr_comment


class TestPRHelperFunctions(unittest.TestCase):
    def test_build_pr_prompt_contains_metadata(self):
        prompt = build_pr_prompt(
            title="feat: add PR analyzer",
            body="Adds automated review checklist.",
            files_summary="File: src/pr_analyzer.py (+100/-0)"
        )
        self.assertIn("feat: add PR analyzer", prompt)
        self.assertIn("review_checklist", prompt)
        self.assertIn("src/pr_analyzer.py", prompt)

    def test_format_pr_comment_structure(self):
        analysis = {
            "summary": "Adds PR analysis module.",
            "risk_level": "low",
            "review_checklist": ["Check error handling", "Verify unit tests"],
            "changelog_entry": "feat: add PR review analyzer"
        }
        comment = format_pr_comment(analysis)
        self.assertIn("Automated PR Context", comment)
        self.assertIn("`LOW`", comment)
        self.assertIn("- [ ] Check error handling", comment)
        self.assertIn("feat: add PR review analyzer", comment)


if __name__ == "__main__":
    unittest.main()
