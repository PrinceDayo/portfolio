# Entra ID access review

Flag synthetic inactive privileged accounts.

## Run locally
Requires Python 3.10+; no dependencies or credentials.

```sh
python projects/entra-access-review/main.py
python projects/entra-access-review/test_main.py
```

## Scope
Runnable offline prototype using synthetic data. Findings are illustrative, not live tenant assessments. No production changes or client records.

## Roadmap
- Expand validation and edge-case coverage.
- Add documented export adapters and reporting.
