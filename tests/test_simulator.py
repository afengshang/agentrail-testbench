from pathlib import Path
import unittest

from agentrail.loader import load_scenario
from agentrail.risk import evaluate_risk
from agentrail.simulator import simulate


class SimulatorTests(unittest.TestCase):
    def test_approved_scenario_creates_virtual_fill(self) -> None:
        scenario = load_scenario(Path("fixtures/valid-buy.json"))

        result = simulate(scenario, evaluate_risk(scenario))

        self.assertEqual(result.status, "SIMULATED")
        self.assertEqual(result.fill_price, scenario.candles[-1].close)

    def test_rejected_scenario_never_creates_fill(self) -> None:
        scenario = load_scenario(Path("fixtures/risk-rejected.json"))

        result = simulate(scenario, evaluate_risk(scenario))

        self.assertEqual(result.status, "SKIPPED")
        self.assertIsNone(result.fill_price)
