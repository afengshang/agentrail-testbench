# Evidence Index

## Reproducible local commands

```powershell
python -m unittest discover -s tests -v
python -m agentrail validate fixtures/valid-buy.json
python -m agentrail run fixtures/valid-buy.json --output evidence/runs/valid-buy
python -m agentrail run fixtures/risk-rejected.json --output evidence/runs/risk-rejected
python -m agentrail report evidence/runs/valid-buy/result.json --output evidence/runs/valid-buy/re-rendered.html
```

## Included evidence artifacts

| Scenario | Result | Evidence files |
| --- | --- | --- |
| `valid-buy` | approved simulated fill | `evidence/runs/valid-buy/result.json`, `report.html`, `evidence-manifest.json` |
| `risk-rejected` | rejected, no simulated fill | `evidence/runs/risk-rejected/result.json`, `report.html`, `evidence-manifest.json` |

## Public URL mapping

Pending GitHub release verification.
