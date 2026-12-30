# Exchange migration readiness

Validate sample mailbox migration prerequisites.

## Run locally
Requires Python 3.10+; no dependencies or credentials.

```sh
python projects/exchange-migration-readiness/main.py
python projects/exchange-migration-readiness/test_main.py
```

## Scope
Runnable offline prototype using synthetic data. Findings are illustrative, not live tenant assessments. No production changes or client records.

## Roadmap
- Expand validation and edge-case coverage.
- Add documented export adapters and reporting.
