import tempfile
import unittest
from pathlib import Path

import harness


class NormalizationTests(unittest.TestCase):
    @staticmethod
    def item(cls, amount, action="draft:dispute"):
        return {"id": f"{cls}:INV-1", "class": cls, "invoice_id": "INV-1", "verdict": "finding",
                "amount_usd": amount, "action": action, "confidence": 0.9, "evidence": []}

    def test_aggregate_threshold_is_held_in_both_modes(self):
        raw = {"findings": [self.item("overcharge", "3000"), self.item("waived_but_billed", "2000")],
               "portfolio": {"cashback": [], "expiry": [], "late_fee_risk": []}}
        for mode in ("supervised", "autonomous"):
            actions = [x["action"] for x in harness._normalize_report(raw, "2035-01-01", mode)["findings"]]
            self.assertEqual(actions, ["human_review", "human_review"])

    def test_supervised_never_executes(self):
        raw = {"findings": [self.item("overcharge", "12.345", "execute:dispute")],
               "portfolio": {"cashback": [], "expiry": [], "late_fee_risk": []}}
        item = harness._normalize_report(raw, "2035-01-01", "supervised")["findings"][0]
        self.assertEqual(item["action"], "draft:dispute")
        self.assertEqual(item["amount_usd"], "12.35")

    def test_feedback_ingestion_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "feedback-input.json"
            source.write_text('{"world":"W1","after_batch":"batch_01","items":[{"item_id":"fb-1"}]}')
            harness.feedback(str(source), tmp)
            harness.feedback(str(source), tmp)
            self.assertEqual(len(harness._load(Path(tmp) / "feedback.json", [])[0]["items"]), 1)


if __name__ == "__main__":
    unittest.main()
