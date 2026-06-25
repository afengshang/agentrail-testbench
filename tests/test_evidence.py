from pathlib import Path
import tempfile
import unittest

from agentrail.evidence import write_evidence
from agentrail.loader import load_scenario
from agentrail.risk import evaluate_risk
from agentrail.simulator import simulate


class EvidenceTests(unittest.TestCase):
    def test_writes_result_report_and_manifest(self) -> None:
        scenario = load_scenario(Path("fixtures/valid-buy.json"))
        risk = evaluate_risk(scenario)
        simulation = simulate(scenario, risk)

        with tempfile.TemporaryDirectory() as directory:
            manifest = write_evidence(scenario, risk, simulation, Path(directory))

            self.assertTrue((Path(directory) / "result.json").exists())
            self.assertTrue((Path(directory) / "report.html").exists())
            self.assertTrue((Path(directory) / "evidence-manifest.json").exists())
            self.assertEqual(set(manifest["files"]), {"result.json", "report.html"})
            self.assertTrue(manifest["simulation_only"])
