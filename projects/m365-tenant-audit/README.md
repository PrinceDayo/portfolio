# Microsoft 365 tenant audit

Review synthetic tenant settings for MFA and external forwarding.

## Run locally
Requires Python 3.10+; no dependencies or credentials.

```sh
python projects/m365-tenant-audit/main.py
python projects/m365-tenant-audit/test_main.py
```

## Scope
Runnable offline prototype using synthetic data. Findings are illustrative, not live tenant assessments. No production changes or client records.

## Roadmap
- Expand validation and edge-case coverage.
- Add documented export adapters and reporting.
