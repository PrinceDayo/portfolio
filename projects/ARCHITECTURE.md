# Architecture and implementation guide

```mermaid
flowchart LR
 A[Synthetic JSON] --> B[Ten rule engines]
 B --> C[Shared report runner]
 C --> D[JSON and CSV reports]
 C --> E[CI artifacts]
 A --> F[Browser dashboard]
 G[Authorized test tenant] --> H[Optional read-only license adapter]
 H --> I[Private output]
```

## Local execution
Run `python projects/run_all.py --test --output reports` or `pwsh -File projects/Invoke-PortfolioReport.ps1`. Open dashboard.html via GitHub Pages. No cloud credentials are needed for the ten labs.

## Optional Microsoft Graph integration
The license inventory adapter uses GET /v1.0/subscribedSkus. An authorized administrator must approve the least-privileged LicenseAssignment.Read.All permission as applicable to the authentication flow. Supply a short-lived token through GRAPH_ACCESS_TOKEN in a private environment. Never commit tokens or real tenant output. Run `python projects/graph_inventory.py --output private-license-inventory.json`. This adapter is separate from the synthetic rule engines; it does not claim to implement live data collection for every lab.

## Azure Automation
Import the sample runbook into a PowerShell 7 Automation account with Az.Accounts available. An authorized administrator must configure a managed identity and approve the required Graph application permission. Test manually in a nonproduction tenant before scheduling. Keep job output private. No resources or schedules are deployed by this repository.

## Release process
CI runs tests and publishes report artifacts on pushes. Use reviewed changes and version tags for future releases. No production deployment is performed.
