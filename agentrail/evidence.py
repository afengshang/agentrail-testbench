import hashlib
import html
import json
from dataclasses import asdict
from decimal import Decimal
from pathlib import Path
from typing import Any

from agentrail.models import Scenario
from agentrail.risk import RiskResult
from agentrail.simulator import SimulationResult


def _json_default(value: object) -> str:
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f"unsupported value: {type(value)!r}")


def render_report(result: dict[str, Any]) -> str:
    payload = html.escape(
        json.dumps(result, default=_json_default, indent=2, sort_keys=True)
    )
    scenario_id = html.escape(str(result["scenario"]["scenario_id"]))
    return (
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        f"<title>AgentRail report</title></head><body><h1>{scenario_id}</h1>"
        f"<pre>{payload}</pre></body></html>"
    )


def write_evidence(
    scenario: Scenario,
    risk: RiskResult,
    simulation: SimulationResult,
    output_dir: Path,
) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "scenario": asdict(scenario),
        "risk": asdict(risk),
        "simulation": asdict(simulation),
        "simulation_only": True,
    }

    result_path = output_dir / "result.json"
    result_path.write_text(
        json.dumps(result, default=_json_default, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    report_path = output_dir / "report.html"
    report_path.write_text(render_report(result), encoding="utf-8")

    files = {
        path.name: hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (result_path, report_path)
    }
    manifest: dict[str, Any] = {
        "scenario_id": scenario.scenario_id,
        "files": files,
        "simulation_only": True,
    }
    (output_dir / "evidence-manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return manifest
