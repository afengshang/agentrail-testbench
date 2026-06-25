from pathlib import Path
import unittest

from agentrail.loader import load_scenario
from agentrail.risk import evaluate_risk


class RiskTests(unittest.TestCase):
    def test_rejects_notional_above_policy_limit(self) -> None:
        result = evaluate_risk(load_scenario(Path("fixtures/risk-rejected.json")))

        self.assertEqual(result.status, "REJECTED")
        self.assertIn("NOTIONAL_EXCEEDS_LIMIT", result.codes)
