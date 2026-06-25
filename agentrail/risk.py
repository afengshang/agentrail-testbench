from dataclasses import dataclass
from decimal import Decimal

from agentrail.models import Action, Scenario


@dataclass(frozen=True)
class RiskResult:
    status: str
    codes: tuple[str, ...]
    notional: Decimal
    loss_pct: Decimal


def evaluate_risk(scenario: Scenario) -> RiskResult:
    price = scenario.candles[-1].close
    action = scenario.decision.action
    notional = price * scenario.decision.quantity
    codes: list[str] = []
    if action not in scenario.risk_policy.allowed_actions:
        codes.append("ACTION_NOT_ALLOWED")
    if notional > scenario.risk_policy.max_notional:
        codes.append("NOTIONAL_EXCEEDS_LIMIT")
    if action == Action.BUY:
        loss_pct = (price - scenario.decision.stop_loss) / price * Decimal("100")
    elif action == Action.SELL:
        loss_pct = (scenario.decision.stop_loss - price) / price * Decimal("100")
    else:
        loss_pct = Decimal("0")
    if loss_pct < 0 or loss_pct > scenario.risk_policy.max_loss_pct:
        codes.append("STOP_LOSS_OUTSIDE_LIMIT")
    return RiskResult("APPROVED" if not codes else "REJECTED", tuple(codes), notional, loss_pct)
