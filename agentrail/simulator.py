from dataclasses import dataclass
from decimal import Decimal

from agentrail.models import Scenario
from agentrail.risk import RiskResult


@dataclass(frozen=True)
class SimulationResult:
    status: str
    fill_price: Decimal | None
    fee: Decimal
    ending_balance: Decimal


def simulate(scenario: Scenario, risk: RiskResult) -> SimulationResult:
    if risk.status != "APPROVED":
        return SimulationResult("SKIPPED", None, Decimal("0"), scenario.starting_balance)

    price = scenario.candles[-1].close
    fee = risk.notional * scenario.risk_policy.fee_bps / Decimal("10000")
    return SimulationResult(
        "SIMULATED", price, fee, scenario.starting_balance - fee
    )
