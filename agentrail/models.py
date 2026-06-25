from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum


class Action(StrEnum):
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"


@dataclass(frozen=True)
class Candle:
    timestamp: str
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: Decimal


@dataclass(frozen=True)
class Decision:
    decision_id: str
    action: Action
    quantity: Decimal
    stop_loss: Decimal
    rationale: str


@dataclass(frozen=True)
class RiskPolicy:
    allowed_actions: tuple[Action, ...]
    max_notional: Decimal
    max_loss_pct: Decimal
    fee_bps: Decimal


@dataclass(frozen=True)
class Scenario:
    scenario_id: str
    symbol: str
    starting_balance: Decimal
    candles: tuple[Candle, ...]
    decision: Decision
    risk_policy: RiskPolicy
