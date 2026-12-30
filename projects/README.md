# Engineering project collection

Ten runnable offline prototypes with synthetic inputs and tests.

- [Microsoft 365 tenant audit](m365-tenant-audit/): Review synthetic tenant settings for MFA and external forwarding.
- [Azure cost governance](azure-cost-governance/): Identify resources exceeding a sample monthly budget.
- [Entra ID access review](entra-access-review/): Flag synthetic inactive privileged accounts.
- [Intune endpoint compliance](intune-compliance/): Evaluate sample encryption and compliance status.
- [Exchange migration readiness](exchange-migration-readiness/): Validate sample mailbox migration prerequisites.
- [Service desk SLA dashboard](service-desk-sla/): Flag unresolved tickets past their target duration.
- [Purview data governance](purview-data-governance/): Review synthetic classification and retention metadata.
- [Teams and SharePoint governance](teams-sharepoint-governance/): Flag sample collaboration spaces lacking ownership or review.
- [Infrastructure health reporting](infrastructure-health/): Evaluate sample backup and disk capacity metrics.
- [AI annotation quality](ai-annotation-quality/): Compare synthetic labels against a reference label.

## Shared tooling
Run `python projects/run_all.py --test` for all tests and reports. See [architecture and integration guide](ARCHITECTURE.md) for PowerShell, Graph and Azure Automation examples.
