import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import mit794_checkpoint as checkpoint


class MIT794CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.names = ["Main", "Statements"] + [f"Test.Module{i}" for i in range(792)]
        self.results = [f"{n} ok 1.05" for n in self.names]

    def observe(self, names, results):
        return checkpoint.reconcile_inventory("\n".join(names), "\n".join(results))

    def test_complete_inventory_is_order_independent(self):
        normal = self.observe(self.names, self.results)
        self.assertEqual(normal["reported_modules_accepted"], 794)
        self.assertEqual(normal, self.observe(self.names[::-1], self.results[::-1]))

    def test_rejects_missing_extra_duplicate_and_failed_records(self):
        for bad in (self.results[1:], self.results + ["Extra ok 1.00"],
                    self.results[:-1] + [self.results[1]],
                    self.results[:-1] + ["Extra ok 1.00"],
                    self.results[:-1] + ["Test.Module791 fail 1.00"],
                    self.results[:-1] + ["Test.Module791 ok 0.00"],
                    self.results[:-1] + ["Test.Module791 ok NaN"]):
            with self.subTest(tail=bad[-1]), self.assertRaises(ValueError):
                self.observe(self.names, bad)

    def test_rejects_ambiguous_and_unscoped_inventories(self):
        for bad in (self.names[:-1] + [self.names[-2]],
                    ["AlternateMain", *self.names[1:]],
                    [*self.names[:-1], "../Module"]):
            with self.subTest(tail=bad[-1]), self.assertRaises(ValueError):
                self.observe(bad, self.results)

    def test_changed_checkpoint_bytes_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "byte or size mismatch"):
            checkpoint.verify_inputs({n: b"altered" for n in checkpoint.PINS})
        with self.assertRaisesRegex(ValueError, "input set"):
            checkpoint.verify_inputs({})

    def test_receipt_does_not_promote_project_or_claim_local_replay(self):
        receipt = json.loads((ROOT / "evidence/mit794/checkpoint.json").read_text())
        self.assertEqual(receipt["reported_modules_accepted"], 794)
        self.assertEqual(receipt["input_sha256"], checkpoint.PINS)
        self.assertEqual(receipt["upstream_commit"], checkpoint.UPSTREAM)
        self.assertEqual(receipt["mathlib_commit"], checkpoint.MATHLIB)
        self.assertFalse(receipt["local_module_build_or_replay"])
        self.assertEqual(receipt["project_authorization"], "NOT_GRANTED")
        self.assertEqual(receipt["project_certification"], "NOT_CERTIFIED")
        self.assertEqual(receipt["certified_project_artifacts"], 0)


if __name__ == "__main__":
    unittest.main()
