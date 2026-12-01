"""Synthetic tests only; no mathematical or authority certification."""
import sys
import unittest
from dataclasses import fields, replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from authorization_m0163 import EvidenceChecks, Verification, certification_decision


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.evidence = EvidenceChecks(*([Verification.PASS] * 8))

    def test_default_closed(self):
        self.assertEqual(certification_decision(self.evidence), "GATE_CLOSED")

    def test_explicit_false_closed(self):
        self.assertEqual(certification_decision(self.evidence, False), "GATE_CLOSED")

    def test_truthy_nonboolean_closed(self):
        for value in (1, "true", None):
            self.assertEqual(certification_decision(self.evidence, value), "GATE_CLOSED")

    def test_all_pass_is_eligibility_only(self):
        self.assertEqual(certification_decision(self.evidence, True), "ELIGIBLE_FOR_CERTIFICATION")

    def test_every_nonpass_blocks(self):
        for field in fields(self.evidence):
            for value in (Verification.FAIL, Verification.UNKNOWN, Verification.REVOKED, "PASS", None):
                with self.subTest(field=field.name, value=value):
                    evidence = replace(self.evidence, **{field.name: value})
                    self.assertEqual(certification_decision(evidence, True), "NOT_CERTIFIED")


if __name__ == "__main__":
    unittest.main()
