from dataclasses import dataclass

from agentrail.models import Scenario


@dataclass(frozen=True)
class ValidationResult:
    codes: tuple[str, ...]

    @property
    def is_valid(self) -> bool:
        return not self.codes


def validate_scenario(scenario: Scenario) -> ValidationResult:
    codes: list[str] = []
    if not scenario.candles:
        codes.append("CANDLES_EMPTY")
    if any(
        left.timestamp >= right.timestamp
        for left, right in zip(scenario.candles, scenario.candles[1:])
    ):
        codes.append("CANDLES_NOT_CHRONOLOGICAL")
    if scenario.decision.quantity < 0:
        codes.append("QUANTITY_NEGATIVE")
    if scenario.starting_balance < 0:
        codes.append("STARTING_BALANCE_NEGATIVE")
    return ValidationResult(tuple(codes))
