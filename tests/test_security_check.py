import unittest
from src.security_check import build_security_prompt, format_security_report


class TestSecurityModule(unittest.TestCase):
    def test_prompt_contains_diff(self):
        prompt = build_security_prompt("+ eval('1+1')")
        self.assertIn("eval('1+1')", prompt)
        self.assertIn("risk_score", prompt)

    def test_format_report_with_findings(self):
        result = {
            "risk_score": 75,
            "findings": [
                {"severity": "high", "file": "src/utils.py", "issue": "Unsafe eval usage"}
            ],
            "recommendation": "Replace eval with ast.literal_eval."
        }
        report = format_security_report(result)
        self.assertIn("75/100", report)
        self.assertIn("[HIGH]", report)
        self.assertIn("Unsafe eval usage", report)

    def test_format_report_clean(self):
        result = {"risk_score": 0, "findings": [], "recommendation": "Safe to merge."}
        report = format_security_report(result)
        self.assertIn("No obvious security issues", report)
        self.assertIn("Safe to merge", report)


if __name__ == "__main__":
    unittest.main()
