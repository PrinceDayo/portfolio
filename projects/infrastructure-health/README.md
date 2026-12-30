# Infrastructure health reporting

Evaluate sample backup and disk capacity metrics.

## Run locally
Requires Python 3.10+; no dependencies or credentials.

```sh
python projects/infrastructure-health/main.py
python projects/infrastructure-health/test_main.py
```

## Scope
Runnable offline prototype using synthetic data. Findings are illustrative, not live tenant assessments. No production changes or client records.

## Roadmap
- Expand validation and edge-case coverage.
- Add documented export adapters and reporting.
