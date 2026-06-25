# AgentRail Testbench

AgentRail is a local, simulation-only contract testbench for trading-Agent
integrations. It uses versioned fixture data to validate a decision, enforce
deterministic risk rules and generate reproducible evidence artifacts.

This project is built for the Bitget AI Base Camp Hackathon S1 Trading Infra
track. It is not a trading bot and it never sends live orders. Its purpose is
to help Agent builders prove that a trading decision can be validated, risk
checked and reproduced from public fixture data.

## Requirements

- Python 3.11 or later
- No API key, exchange account, network access or third-party package

## Install

Clone the repository, then run commands from the repository root:

```powershell
python --version
```

No package installation is required for the default testbench.

## Run locally

```powershell
python -m unittest discover -s tests -v
python -m agentrail validate fixtures/valid-buy.json
python -m agentrail run fixtures/valid-buy.json --output evidence/runs/valid-buy
python -m agentrail report evidence/runs/valid-buy/result.json --output evidence/runs/valid-buy/re-rendered.html
```

Every `run` command only produces a virtual simulated fill from fixture data.
It does not connect to an exchange, request credentials or submit orders.

## CLI Examples

Validate a fixture:

```powershell
python -m agentrail validate fixtures/valid-buy.json
```

Run an approved simulated decision:

```powershell
python -m agentrail run fixtures/valid-buy.json --output evidence/runs/valid-buy
```

Run a rejected simulated decision:

```powershell
python -m agentrail run fixtures/risk-rejected.json --output evidence/runs/risk-rejected
```

Render a report from an existing result:

```powershell
python -m agentrail report evidence/runs/valid-buy/result.json --output evidence/runs/valid-buy/re-rendered.html
```

## Integrate an Agent Output

Create JSON matching `fixtures/valid-buy.json`, preserving decimal values as
strings. Supply the Agent's proposed `action`, `quantity`, `stop_loss` and
plain-language `rationale`; then run `validate` before `run`. A rejected risk
result produces evidence but never a virtual fill.

Expected Agent decision fields:

- `action`: `BUY`, `SELL` or `HOLD`
- `quantity`: decimal string
- `stop_loss`: decimal string or omitted for `HOLD`
- `rationale`: short explanation string

## Verifiable Usage Evidence

The repository includes reproducible evidence generated from local fixtures:

- `evidence/runs/valid-buy/result.json`
- `evidence/runs/valid-buy/report.html`
- `evidence/runs/valid-buy/evidence-manifest.json`
- `evidence/runs/risk-rejected/result.json`
- `evidence/runs/risk-rejected/report.html`
- `evidence/runs/risk-rejected/evidence-manifest.json`

The manifest files include SHA-256 hashes for generated artifacts so another
developer can rerun the CLI and compare outputs.

## Safety Boundaries

- Simulation only; no live exchange execution.
- No UID, API key, private key, passphrase, token, account login or `.env`
  file is required.
- Fixture data is static and local, so results are for reproducibility and
  integration testing, not investment performance.

## Project Structure

```text
agentrail/      Python package and CLI
fixtures/       Example Agent decisions and market fixtures
tests/          Unit tests for validation, risk and evidence generation
evidence/       Reproducible sample outputs
submission/     Hackathon-facing description, checklist and demo script
```
