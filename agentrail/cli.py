import argparse
import json
from pathlib import Path

from agentrail.evidence import render_report, write_evidence
from agentrail.loader import load_scenario
from agentrail.risk import evaluate_risk
from agentrail.simulator import simulate
from agentrail.validation import validate_scenario


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="agentrail")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate")
    validate_parser.add_argument("fixture", type=Path)

    run_parser = subparsers.add_parser("run")
    run_parser.add_argument("fixture", type=Path)
    run_parser.add_argument("--output", type=Path, required=True)

    report_parser = subparsers.add_parser("report")
    report_parser.add_argument("result", type=Path)
    report_parser.add_argument("--output", type=Path, required=True)

    args = parser.parse_args(argv)
    if args.command == "report":
        result = json.loads(args.result.read_text(encoding="utf-8"))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(render_report(result), encoding="utf-8")
        print(f"REPORT WRITTEN: {args.output}")
        return 0

    scenario = load_scenario(args.fixture)
    validation = validate_scenario(scenario)
    if args.command == "validate":
        print("VALID" if validation.is_valid else "INVALID", *validation.codes)
        return 0 if validation.is_valid else 2
    if not validation.is_valid:
        print("INVALID", *validation.codes)
        return 2

    risk = evaluate_risk(scenario)
    simulation = simulate(scenario, risk)
    write_evidence(scenario, risk, simulation, args.output)
    print(f"SIMULATION ONLY: {simulation.status}; risk={risk.status}")
    return 0
