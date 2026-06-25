import json
from decimal import Decimal
from pathlib import Path
from typing import Any

from agentrail.models import Action, Candle, Decision, RiskPolicy, Scenario


class FixtureError(ValueError):
    """Raised when a fixture cannot satisfy the AgentRail contract."""


def _required(data: dict[str, Any], key: str) -> Any:
    if key not in data:
        raise FixtureError(f"missing required field: {key}")
    return data[key]


def load_scenario(path: Path) -> Scenario:
    raw = json.loads(path.read_text(encoding="utf-8"))
    candles = tuple(
        Candle(
            candle["timestamp"],
            Decimal(candle["open"]),
            Decimal(candle["high"]),
            Decimal(candle["low"]),
            Decimal(candle["close"]),
            Decimal(candle["volume"]),
        )
        for candle in _required(raw, "candles")
    )
    decision = _required(raw, "decision")
    policy = _required(raw, "risk_policy")
    return Scenario(
        scenario_id=_required(raw, "scenario_id"),
        symbol=_required(raw, "symbol"),
        starting_balance=Decimal(_required(raw, "starting_balance")),
        candles=candles,
        decision=Decision(
            decision["decision_id"],
            Action(decision["action"]),
            Decimal(decision["quantity"]),
            Decimal(decision["stop_loss"]),
            decision["rationale"],
        ),
        risk_policy=RiskPolicy(
            tuple(Action(item) for item in policy["allowed_actions"]),
            Decimal(policy["max_notional"]),
            Decimal(policy["max_loss_pct"]),
            Decimal(policy["fee_bps"]),
        ),
    )
