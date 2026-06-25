# Demo Video Script

Target length: 2-3 minutes.

## 0:00-0:20 — Problem

"Trading Agents can output decisions, but builders need a reproducible way to
prove that a decision schema, risk gate and evidence trail work before any live
exchange integration is enabled."

## 0:20-0:50 — Project overview

Show the repository structure: `agentrail/`, `fixtures/`, `tests/`,
`evidence/` and `submission/`. Explain that this is Trading Infra, not a live
trading bot.

## 0:50-1:40 — Run the testbench

Run:

```powershell
python -m unittest discover -s tests -v
python -m agentrail validate fixtures/valid-buy.json
python -m agentrail run fixtures/valid-buy.json --output evidence/runs/valid-buy
python -m agentrail run fixtures/risk-rejected.json --output evidence/runs/risk-rejected
```

Highlight that one fixture is approved and one is rejected by deterministic
risk rules.

## 1:40-2:20 — Evidence

Open `evidence/runs/valid-buy/report.html` and
`evidence/runs/valid-buy/evidence-manifest.json`. Explain the JSON result,
HTML report and SHA-256 manifest.

## 2:20-3:00 — Safety and submission fit

"AgentRail is simulation-only. It requires no UID, credentials, account login
or real funds. For the Trading Infra track, the public GitHub repo contains the
README, usage examples, integration contract and verifiable evidence records."
