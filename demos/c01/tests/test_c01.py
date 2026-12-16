"""Expected outcomes for C01's bounded reconciliation rules."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from c01_reconcile import reconcile, run_fixture, verify_observed

ROOT = Path(__file__).resolve().parents[1]


class C01Tests(unittest.TestCase):
    def test_fixture_preserves_local_changes_and_applies_approved_delta(self):
        result = run_fixture(ROOT / "fixtures" / "c01_synthetic_case.json")
        self.assertEqual(result["proposal"]["status"], "PROPOSAL_READY")
        self.assertEqual(result["proposal"]["candidate"], {
            "data_source": "public_dataset", "review_required": True,
            "local_checkpoint": "checkpoint_2", "weekly_hours": 3,
            "local_exception": "preserve",
        })
        self.assertEqual([c["field"] for c in result["proposal"]["changes"]], ["data_source"])
        self.assertEqual(result["verification"]["status"], "READBACK_MATCH")

    def test_conflict_blocks_entire_candidate_even_with_other_safe_change(self):
        result = reconcile({"a": 1, "b": 1}, {"a": 2, "b": 1}, {"a": 3, "b": 2})
        self.assertEqual(result["status"], "CONFLICT_REVIEW_REQUIRED")
        self.assertEqual(result["conflicts"][0]["field"], "a")
        self.assertIsNone(result["candidate"])
        self.assertEqual(result["changes"], [])
        self.assertEqual(verify_observed(result, {"a": 3, "b": 2})["status"], "NOT_VERIFIABLE")

    def test_identical_concurrent_change_does_not_need_reapplication(self):
        result = reconcile({"a": 1}, {"a": 2}, {"a": 2})
        self.assertEqual(result["status"], "NO_CHANGE_REQUIRED")
        self.assertEqual(result["candidate"], {"a": 2})

    def test_local_deletion_and_approved_addition_are_preserved(self):
        result = reconcile({"a": 1}, {}, {"a": 1, "b": None})
        self.assertEqual(result["candidate"], {"b": None})

    def test_approved_deletion_removes_unchanged_field(self):
        result = reconcile({"a": 1, "b": 2}, {"a": 1, "b": 3}, {"b": 2})
        self.assertEqual(result["candidate"], {"b": 3})

    def test_deletion_conflicts_with_local_edit(self):
        result = reconcile({"a": 1}, {"a": 2}, {})
        self.assertEqual(result["status"], "CONFLICT_REVIEW_REQUIRED")

    def test_missing_null_and_boolean_integer_are_distinct(self):
        self.assertEqual(reconcile({}, {"a": None}, {"a": 1})["status"],
                         "CONFLICT_REVIEW_REQUIRED")
        self.assertEqual(reconcile({"a": 1}, {"a": True}, {"a": 2})["status"],
                         "CONFLICT_REVIEW_REQUIRED")

    def test_inputs_not_mutated(self):
        records = [{"a": 1}, {"a": 1, "b": 2}, {"a": 3}]
        before = copy.deepcopy(records)
        reconcile(*records)
        self.assertEqual(records, before)

    def test_invalid_nested_values_rejected(self):
        self.assertEqual(reconcile({"a": []}, {}, {})["status"], "INVALID_INPUT")

    def test_readback_mismatch_detects_missing_extra_and_changed_fields(self):
        proposal = reconcile({"a": 1, "b": 2}, {"a": 1, "b": 2}, {"a": 3, "b": 2})
        result = verify_observed(proposal, {"a": 4, "c": 9})
        self.assertEqual(result["status"], "READBACK_MISMATCH")
        self.assertEqual(result["mismatched_fields"], ["a", "b", "c"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
