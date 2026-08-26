import unittest

from provider_run_evidence.core import Observation, normalize, summarize


class EvidenceTests(unittest.TestCase):
    def test_provider_states_are_normalized(self):
        result = normalize(
            Observation("sagemaker", "x", "Completed", 10), now=10, max_age=1
        )
        self.assertEqual("succeeded", result["state"])
        self.assertTrue(result["terminal"])

    def test_stale_evidence_is_explicit(self):
        result = normalize(Observation("modal", "x", "running", 1), now=10, max_age=2)
        self.assertFalse(result["fresh"])

    def test_summary_orders_runs_stably(self):
        items = [
            Observation("modal", "b", "pending", 1),
            Observation("modal", "a", "pending", 1),
        ]
        self.assertEqual(
            ["a", "b"],
            [item["run_id"] for item in summarize(items, now=1, max_age=1)["runs"]],
        )

    def test_unknown_state_fails_closed(self):
        with self.assertRaises(ValueError):
            normalize(Observation("modal", "x", "mystery", 1), now=1, max_age=1)


if __name__ == "__main__":
    unittest.main()
