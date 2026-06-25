from decimal import Decimal
import unittest

from agentrail.models import Action, Candle, Decision, RiskPolicy, Scenario


class ScenarioModelTests(unittest.TestCase):
    def test_scenario_keeps_decimal_values_and_action(self) -> None:
        scenario = Scenario(
            scenario_id="case-1",
            symbol="BTCUSDT",
            starting_balance=Decimal("10000"),
            candles=(
                Candle(
                    "2026-01-01T00:00:00Z",
                    Decimal("1"),
                    Decimal("2"),
                    Decimal("0.5"),
                    Decimal("1.5"),
                    Decimal("7"),
                ),
            ),
            decision=Decision(
                "decision-1", Action.BUY, Decimal("0.01"), Decimal("1.4"), "test"
            ),
            risk_policy=RiskPolicy(
                (Action.BUY,), Decimal("100"), Decimal("5"), Decimal("10")
            ),
        )

        self.assertEqual(scenario.decision.action, Action.BUY)
        self.assertEqual(scenario.candles[-1].close, Decimal("1.5"))
