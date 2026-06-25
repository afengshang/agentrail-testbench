from pathlib import Path
import subprocess
import tempfile
import unittest


class CliTests(unittest.TestCase):
    def test_run_writes_evidence_and_labels_simulation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            completed = subprocess.run(
                [
                    "python",
                    "-m",
                    "agentrail",
                    "run",
                    "fixtures/valid-buy.json",
                    "--output",
                    directory,
                ],
                check=False,
                text=True,
                capture_output=True,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertIn("SIMULATION ONLY", completed.stdout)
            self.assertTrue((Path(directory) / "evidence-manifest.json").exists())

    def test_report_renders_existing_result(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            first_run = subprocess.run(
                [
                    "python",
                    "-m",
                    "agentrail",
                    "run",
                    "fixtures/valid-buy.json",
                    "--output",
                    str(output),
                ],
                check=False,
                text=True,
                capture_output=True,
            )
            self.assertEqual(first_run.returncode, 0, first_run.stderr)
            completed = subprocess.run(
                [
                    "python",
                    "-m",
                    "agentrail",
                    "report",
                    str(output / "result.json"),
                    "--output",
                    str(output / "re-rendered.html"),
                ],
                check=False,
                text=True,
                capture_output=True,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertIn("REPORT WRITTEN", completed.stdout)
            self.assertTrue((output / "re-rendered.html").exists())
