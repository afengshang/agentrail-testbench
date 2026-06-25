from decimal import Decimal
import unittest

from agentrail.models import Action, Candle, Decision, RiskPolicy, Scenario
from agentrail.validation import validate_scenario


class ValidationTests(unittest.TestCase):
    def test_reports_out_of_order_timestamps(self) -> None:
        scenario = Scenario(
            "case-2",
            "BTCUSDT",
            Decimal("10"),
            (
                Candle(
                    "2026-01-02T00:00:00Z",
                    Decimal("1"),
                    Decimal("1"),
                    Decimal("1"),
                    Decimal("1"),
                    Decimal("1"),
                ),
                Candle(
                    "2026-01-01T00:00:00Z",
                    Decimal("1"),
                    Decimal("1"),
                    Decimal("1"),
                    Decimal("1"),
                    Decimal("1"),
                ),
            ),
            Decision("d", Action.BUY, Decimal("1"), Decimal("0.9"), "x"),
            RiskPolicy((Action.BUY,), Decimal("5"), Decimal("20"), Decimal("0")),
        )

        self.assertIn("CANDLES_NOT_CHRONOLOGICAL", validate_scenario(scenario).codes)
