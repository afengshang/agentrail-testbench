# AgentRail Testbench — Submission Draft

## 1. Problem and target user

Trading-Agent builders need a repeatable way to prove that a proposed trade can
be validated, risk checked and reproduced before any exchange integration or
live order path exists. A successful tool call alone does not prove that the
Agent decision schema, risk constraints or evidence outputs are stable.

## 2. Solution and product flow

AgentRail Testbench is a local, simulation-only Trading Infra CLI. A developer
provides a versioned JSON fixture containing OHLCV candles, an Agent decision
and risk settings. The tool validates the fixture, applies deterministic risk
rules and generates a virtual simulated result. Each run exports JSON output,
an HTML report and a SHA-256 evidence manifest.

## 3. AI/Agent or trading mechanism

The Agent-facing contract is the structured decision payload: `action`,
`quantity`, `stop_loss` and `rationale`. AgentRail does not predict markets or
submit trades. It checks whether the proposed decision respects schema,
notional and stop-loss boundaries, then records either an approved simulated
fill or a rejected risk outcome.

## 4. Evidence, demo and limitations

The project includes 10 unit tests and two reproducible evidence runs:

- `valid-buy`: approved and simulated.
- `risk-rejected`: rejected and skipped.

All evidence is based on static local fixtures. It is useful for Agent
integration testing, reproducibility and safety review; it is not proof of
real exchange execution, user adoption or investment performance.

## Public links

| Item | Status | Link |
| --- | --- | --- |
| GitHub repository | verified public | https://github.com/afengshang/agentrail-testbench |
| Web deployment | not required | local CLI demo |
| Demo video | optional | script included in `submission/DEMO_VIDEO_SCRIPT.md` |
