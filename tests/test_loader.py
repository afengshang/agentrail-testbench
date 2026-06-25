from pathlib import Path
import unittest

from agentrail.loader import FixtureError, load_scenario


class LoaderTests(unittest.TestCase):
    def test_loads_valid_fixture(self) -> None:
        scenario = load_scenario(Path("fixtures/valid-buy.json"))

        self.assertEqual(scenario.symbol, "BTCUSDT")

    def test_rejects_missing_scenario_id(self) -> None:
        with self.assertRaisesRegex(FixtureError, "scenario_id"):
            load_scenario(Path("fixtures/invalid-schema.json"))
