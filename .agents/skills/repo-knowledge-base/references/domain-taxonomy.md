# Domain Taxonomy

Per repository governance rules in `AGENTS.md`, every workflow must declare a domain in its `README.md`. The skill requires this classification during scaffolding and auditing.

| Domain | Slug | When to use | Required sections in README/docs |
|---|---|---|---|
| System/workflow mapping | `mapping` | Documents how business processes map to systems/workflows | Purpose, Scope, Mapped flow, Traceability |
| Integrations and automation | `integracao` | System integration, Python/VBA scripts, process automation | Purpose, Inputs/Outputs, Integration rules, How to use, Validation |
| Financial controls | `controles-financeiros` | Validations, thresholds, approvals, internal controls | Purpose, Controls, Auditable rules, Risks, How to validate (expected vs. actual) |
| Reconciliation and consistency | `reconciliacao` | Data matching, reconciliations, data consistency | Purpose, Reconciliation rules, `reconciliation.md`, Expected vs. actual validation |
| Document traceability | `traceabilidade` | Inputs→rules→outputs lineage, audit trail | Purpose, Inputs/Rules/Outputs, Sources/Assumptions, CHANGELOG |
| Dashboards and alerts | `dashboards` | Dashboards, key indicators, automated alerts | Purpose, Metrics, Data source, Alert rules, How to validate |
| Data governance | `governanca` | Data quality, data dictionary, policies, lineage | Purpose, Governance rules, Dictionary, Controls |
| Marketplace / new markets | `marketplace` | Marketplace initiatives, new market expansion | Purpose, Market scope, Rules, Metrics |

## Rules

- One workflow = one primary domain. If spanning domains, select the dominant domain and note secondary domains under "Scope".
- For `reconciliacao` and `controles-financeiros`, `docs/reconciliation.md` is mandatory (rules + expected vs. actual validation, `AGENTS.md`).
- Every workflow, regardless of domain, must include: Purpose (1–2 sentences), Scope (inputs/outputs), Rules/Controls, Traceability (inputs→rules→outputs + `CHANGELOG.md#[Unreleased]`), Sources/Assumptions, How to validate.
- Never invent proprietary systems. If necessary information is not in the repository, ask the author; use placeholders only if explicitly requested (`AGENTS.md`).
- Header example in `README.md`:
  ```markdown
  # reconciliacao-pagamentos
  Dominio: reconciliacao
  ```
