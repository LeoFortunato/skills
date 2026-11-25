---
name: mcp-brasil-public-apis
description: "Query connected Brazilian public-data APIs for CNPJ, CEP, economic, legislative, procurement, election, or geographic records. Use when the task needs current public records and the relevant MCP tools are connected; not for general web research."
---

# Queries with mcp-brasil

Use tools to query Brazilian public data. Tool availability varies across APIs; confirm available tools before executing queries.

## Query Workflow

1. Find the exact tool by calling `recomendar_tools` with `{"query":"<question>"}`. Use `listar_features` to verify coverage.
2. For multi-source queries, plan execution with `planejar_consulta`. Run independent calls in parallel with `executar_lote`.
3. Call the recommended tool with required arguments. Do not invent parameters or fill in missing data with assumptions.
4. If an error or empty response occurs, retry once. If it persists, report what happened; an empty response alone does not prove the fact does not exist.

## Presenting Results

- Identify the queried APIs and data reference period.
- When comparing sources, align time period, geographic scope, and metric definitions. Explain unreconciled differences.
- Separate retrieved data from inferences and missing information.
- Use only public tools that do not require private credentials. Explain limitations if access depends on private credentials.

Consult `listar_datasets_disponiveis` when local server datasets are relevant to the query.
