# Reusable Skills

Platform-neutral, reusable skills. Each skill packages its instructions and any
supporting references needed to apply it consistently in different tools,
projects, and execution environments. The repository is maintained directly from
its `.agents/skills/` directory.

[![skills.sh](https://skills.sh/b/LeoFortunato/skills)](https://skills.sh/LeoFortunato/skills)

## Installation

List the skills available in this repository:

```bash
npx skills add LeoFortunato/skills --list
```

## Available skills

### `asset-allocation`

Determines strategic and tactical capital allocation across asset classes (MVO,
Black-Litterman, risk parity, glide paths, core-satellite), adapted for
Brazilian asset classes, high real interest rates, and local tax/liquidity rules.

```bash
npx skills add LeoFortunato/skills --skill asset-allocation
```

*Note: Adapted for Brazil from [joellewis/finance_skills](https://github.com/joellewis/finance_skills).*

### `audit-xls`

Audits spreadsheets for formula errors, hardcodes, and financial-model
integrity, adapted for Brazilian numeric/date locales, 252-business-day
compounding, gross/net IRPF bases, and FGC limits.

```bash
npx skills add LeoFortunato/skills --skill audit-xls
```

*Note: Adapted for Brazil from [anthropics/financial-services](https://github.com/anthropics/financial-services).*

### `better-portuguese`

Writes, revises, or translates editorial Brazilian Portuguese for external
publication (sites, social media, blogs, landing pages, presentations) and
executive/C-level memos, free from AI clichés and literal English translations.

```bash
npx skills add LeoFortunato/skills --skill better-portuguese
```

### `brazilian-financial-integration`

Modularized guide for Brazilian financial integrations covering PIX, Banco do
Brasil API, boletos, CPF/CNPJ formatting, installments, interest, and testing
pitfalls.

```bash
npx skills add LeoFortunato/skills --skill brazilian-financial-integration
```

*Note: Modularized and adapted from [rafaelkamimura/claude-tools](https://github.com/rafaelkamimura/claude-tools).*

### `catalogo-motopecas-sku`

Searches motorcycle parts manufacturer catalogs, reconciles fitment tables and
applications, verifies GTIN/GS1 and compulsory conformity, and prepares
commercial SKU records by manufacturer part number.

```bash
npx skills add LeoFortunato/skills --skill catalogo-motopecas-sku
```

### `clean-data-xls`

Cleans messy spreadsheet data (whitespace, casing, numbers-as-text, dates,
duplicates, encoding), adapted for Brazilian bank/brokerage CSV/XLSX exports,
`R$` formatting, `DD/MM/AAAA` dates, and B3 ticker normalization.

```bash
npx skills add LeoFortunato/skills --skill clean-data-xls
```

*Note: Adapted for Brazil from [anthropics/financial-services](https://github.com/anthropics/financial-services).*

### `codex-session-recovery`

Lists and accesses previous Codex sessions scoped to the current repository from
local `~/.codex` logs, matching by repository path or git remote rather than
listing all sessions across the machine.

```bash
npx skills add LeoFortunato/skills --skill codex-session-recovery
```

### `crie-script`

Generates and standardizes bash training and evaluation run scripts for PyTorch
experiments with optional pretrained checkpoint resolution, minimal variable
overhead, and incremental seed management.

```bash
npx skills add LeoFortunato/skills --skill crie-script
```

### `doc-coauthoring`

Structured three-stage workflow (context gathering, iterative refinement,
reader testing) for co-authoring documentation, adapted for PT-BR financial
plans, IPS documents, and decision records.

```bash
npx skills add LeoFortunato/skills --skill doc-coauthoring
```

*Note: Adapted for Brazil from [anthropics/skills](https://github.com/anthropics/skills).*

### `domain-modeling`

Builds and sharpens a project's domain model, ubiquitous language
(`CONTEXT.md`), context maps (`CONTEXT-MAP.md`), and Architectural Decision
Records (ADRs).

```bash
npx skills add LeoFortunato/skills --skill domain-modeling
```

*Note: Adapted from [Matt Pocock's skills repository](https://github.com/mattpocock/skills/tree/main).*

### `dsh-find-simplifications`

Finds non-obvious codebase simplification candidates, audits speculative or
dead surfaces, evaluates hand-rolled code against dependencies and platform
built-ins, and creates structured simplification proposals.

```bash
npx skills add LeoFortunato/skills --skill dsh-find-simplifications
```

*Note: Adapted from [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness).*

### `financial-planning-workflow`

Orchestrates comprehensive personal financial planning (cash flow, retirement,
scenarios, estate, insurance), adapted for Brazil (INSS, PGBL/VGBL, IRPF,
come-cotas, Tesouro Direto, ITCMD, and BRL conventions).

```bash
npx skills add LeoFortunato/skills --skill financial-planning-workflow
```

*Note: Adapted for Brazil from [joellewis/finance_skills](https://github.com/joellewis/finance_skills).*

### `fixed-income-portfolio`

Reviews fixed-income portfolios (pricing, duration, DV01, cashflow waterfalls,
rate scenarios), adapted for Brazilian instruments (Tesouro Direto, CDB,
LCI/LCA, CRI/CRA, Debêntures), DU/252, CDI/IPCA/IMA-B, IR regressivo, and FGC.

```bash
npx skills add LeoFortunato/skills --skill fixed-income-portfolio
```

*Note: Adapted for Brazil from [anthropics/financial-services](https://github.com/anthropics/financial-services).*

### `goal-prompt-writer`

Creates, reviews, and refines durable prompts for long-running coding work. It
helps define scope, constraints, validation checkpoints, approval boundaries,
and stopping conditions without assuming a particular assistant, command
syntax, model, or host platform.

```bash
npx skills add LeoFortunato/skills --skill goal-prompt-writer
```

### `grilling`

Stress-tests plans, designs, and decisions through relentless frontier-based
interview rounds, with an optional documentation mode for capturing ADRs and
glossary entries.

```bash
npx skills add LeoFortunato/skills --skill grilling
```

*Note: Adapted from [Matt Pocock's skills repository](https://github.com/mattpocock/skills/tree/main).*

### `image-ecommerce`

PT-BR guide and prompt generator for e-commerce product photography tailored to
Shopee, Mercado Livre, Shein, TikTok Shop, and Temu.

```bash
npx skills add LeoFortunato/skills --skill image-ecommerce
```

*Note: Rewritten and adapted from [starchild-ai-agent/official-skills](https://github.com/starchild-ai-agent/official-skills).*

### `kaggle-cli`

Command guidance, workflows, and troubleshooting for the Kaggle CLI adapted for
zero-install execution via `uvx kaggle`.

```bash
npx skills add LeoFortunato/skills --skill kaggle-cli
```

*Note: Adapted for `uvx` invocation.*

### `lightning-jobs`

Runs and manages headless training jobs and multi-machine training on Lightning
AI, adapted to `uv run` workflows.

```bash
npx skills add LeoFortunato/skills --skill lightning-jobs
```

*Note: Adapted from [Lightning-AI/skills](https://github.com/Lightning-AI/skills) for `uv run`.*

### `lightning-run-inspector`

Discovers, monitors, and profiles active Lightning AI workloads, running
studios, headless jobs, hardware telemetry, and training progress.

```bash
npx skills add LeoFortunato/skills --skill lightning-run-inspector
```

### `lightning-studio-bootstrap`

Bootstraps, provisions, and validates Lightning AI Studios end-to-end,
including repository cloning, dataset/weight acquisition, checksum verification,
and `uv sync` environment setup.

```bash
npx skills add LeoFortunato/skills --skill lightning-studio-bootstrap
```

### `lightning-studios`

Creates and manages persistent Lightning AI Studios, adapted to `uv run`
invocation without `pip` fallbacks.

```bash
npx skills add LeoFortunato/skills --skill lightning-studios
```

*Note: Adapted from [Lightning-AI/skills](https://github.com/Lightning-AI/skills) for `uv run`.*

### `local-run-inspector`

Inspects, audits, and evaluates local PyTorch training checkpoints (`.pt`),
validates archive integrity and convergence across experiment profiles, and
generates standardized evaluation artifacts.

```bash
npx skills add LeoFortunato/skills --skill local-run-inspector
```

### `manual-generator`

Creates, revises, and validates human-facing corporate DOCX manuals in an
existing company template with document identification and automated
revision-control checks.

```bash
npx skills add LeoFortunato/skills --skill manual-generator
```

### `mcp-brasil-public-apis`

Streamlined workflow for querying keyless Brazilian public-data APIs through
connected `mcp-brasil` MCP tools (`recomendar_tools`, `planejar_consulta`,
`executar_lote`).

```bash
npx skills add LeoFortunato/skills --skill mcp-brasil-public-apis
```

*Note: Simplified and adapted from [reason-machines/trending-skills](https://github.com/reason-machines/trending-skills).*

### `mercado-livre-full-cli`

Queries Mercado Livre seller accounts via Playwright CLI and the official Chrome
extension to inspect Full storage capacity, slots, and allocation dates, and to
plan bulk spreadsheet updates.

```bash
npx skills add LeoFortunato/skills --skill mercado-livre-full-cli
```

### `mercado-livre-full-motopecas`

Researches, compares, and prepares motorcycle parts for Mercado Livre Full
Brazil, covering fitment compatibility, costs, ERP integration, fiscal rules,
and pilot launches.

```bash
npx skills add LeoFortunato/skills --skill mercado-livre-full-motopecas
```

### `modal-bootstrap`

Provisions, uploads assets, and bootstraps persistent Modal Volumes and cloud
storage environments.

```bash
npx skills add LeoFortunato/skills --skill modal-bootstrap
```

### `modal-training`

Configures and parameterizes serverless GPU training workloads on Modal using
dedicated GPUs, persistent volumes, and detached execution.

```bash
npx skills add LeoFortunato/skills --skill modal-training
```

### `new-cnpj-validation`

Implements, reviews, or tests Brazilian CNPJ validation supporting both the legacy
numeric format and the Receita Federal alphanumeric format scheduled for July 2026.

```bash
npx skills add LeoFortunato/skills --skill new-cnpj-validation
```

### `nvidia-kaggle-skill`

Kaggle competition workflows for overview fetches, writeups, kernel research,
submissions, and dataset uploads, adapted for `uv run`.

```bash
npx skills add LeoFortunato/skills --skill nvidia-kaggle-skill
```

*Note: Adapted for `uv run` invocation.*

### `office-mcp`

Reads, creates, converts, and analyzes Word, Excel, PowerPoint, and PDF files
through Office MCP tools with host-neutral MCP client instructions.

```bash
npx skills add LeoFortunato/skills --skill office-mcp
```

*Note: Adapted from [claude-office-skills/skills](https://github.com/claude-office-skills/skills).*

### `orchestrate`

Delegates independent workstreams to subagents and integrates results using the
host's native delegation mechanism without overriding session permissions.

```bash
npx skills add LeoFortunato/skills --skill orchestrate
```

### `pandas-pro`

Streamlined `pandas` 2.0+ workflow for Brazilian tabular ETL and financial/fiscal
reconciliation (preserving CNPJ/CPF/NCM/DF-e keys as strings, BR locale CSV
parsing, `validate=`/`indicator=True` merges, `Decimal`/cent parity, and DuckDB
handoff).

```bash
npx skills add LeoFortunato/skills --skill pandas-pro
```

*Note: Adapted from [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills/tree/main/skills/pandas-pro).*

### `pdf`

Extracts text and tables, merges, splits, OCRs, and generates PDFs, adapted for
Brazilian bank/brokerage statements, SINACOR notes, B3 reports, PT-BR OCR,
and local privacy boundaries.

```bash
npx skills add LeoFortunato/skills --skill pdf
```

*Note: Adapted for Brazil from [anthropics/skills](https://github.com/anthropics/skills).*

### `portfolio-monitoring`

Tracks and analyzes portfolio and company performance against plan, adapted for
personal Brazilian portfolios (BRL, nominal vs. real IPCA, gross vs. net,
CDI/IBOV/IFIX benchmarks, FGC concentration) and B3/FII KPIs.

```bash
npx skills add LeoFortunato/skills --skill portfolio-monitoring
```

*Note: Adapted for Brazil from [anthropics/financial-services](https://github.com/anthropics/financial-services).*

### `portal-tool-cards`

Governance and engineering guide for registering, classifying, and validating
tool and dashboard cards (`card.json`) in a static/SSR project portal.

```bash
npx skills add LeoFortunato/skills --skill portal-tool-cards
```

### `product-marketing`

Creates and maintains product-marketing context documents for physical products
imported from China for B2B and D2C resale in Brazil.

```bash
npx skills add LeoFortunato/skills --skill product-marketing
```

*Note: Adapted from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills).*

### `product-review`

Assesses the commercial feasibility of launching a physical-product brand in
Brazil through concise, evidence-based HTML feasibility studies.

```bash
npx skills add LeoFortunato/skills --skill product-review
```

### `prompt-enhancer`

Refines, reviews, and structures draft prompts and persistent `/goal` objectives
into Technical English prompt contracts with model tier and reasoning effort
recommendations.

```bash
npx skills add LeoFortunato/skills --skill prompt-enhancer
```

### `prompt-refine`

Refines draft prompts, task descriptions, bug reports, and debug findings into
concise, copy-ready prompt contracts across `simple`, `advanced`, `goal`, and
`subagents` modes without meta-prompt framing.

```bash
npx skills add LeoFortunato/skills --skill prompt-refine
```

### `python-design-patterns`

Python design patterns and idioms for clean, maintainable architectures, with
`pytest`-specific references removed.

```bash
npx skills add LeoFortunato/skills --skill python-design-patterns
```

*Note: Adapted from [wshobson/agents](https://github.com/wshobson/agents).*

### `rebalancing`

Maintains target portfolio allocations using calendar, threshold, and
tax-efficient strategies, adapted for Brazil (cash-flow rebalancing, R$ 20k/month
stock exemption, loss carryforward buckets, PGBL/VGBL portability, no wash-sale rule).

```bash
npx skills add LeoFortunato/skills --skill rebalancing
```

*Note: Adapted for Brazil from [joellewis/finance_skills](https://github.com/joellewis/finance_skills).*

### `recording-decisions`

Append-only ADR and decision-log formats for traceable decision history,
adapted for PT-BR financial and long-term planning decisions with explicit
assumptions, BRL amounts, alternatives, and review triggers.

```bash
npx skills add LeoFortunato/skills --skill recording-decisions
```

*Note: Adapted for Brazil from [riekelt/technical-writer](https://github.com/riekelt/technical-writer).*

### `repo-knowledge-base`

Audits, queries, and maintains a repository knowledge base, project index,
company profiles, workflow documentation, traceability, and opportunity backlog.

```bash
npx skills add LeoFortunato/skills --skill repo-knowledge-base
```

### `research`

Produces concise Markdown research notes (~300 words) answering focused
technical questions or fact checks with primary-source citations and retrieval
dates, using Firecrawl MCP when available.

```bash
npx skills add LeoFortunato/skills --skill research
```

### `rq-redis-queue`

Implements and reviews RQ (Redis Queue) background jobs, queues, workers,
retries, scheduling, timeouts, registries, heartbeats, cancellation, and graceful
shutdown for Python asynchronous workflows.

```bash
npx skills add LeoFortunato/skills --skill rq-redis-queue
```

*Note: Adapted from [orchestkit](https://github.com/yonatangross/orchestkit).*

### `skill-factory`

Creates, edits, audits, validates, and packages reusable agent skills with
platform-neutral metadata, scripts, and references.

```bash
npx skills add LeoFortunato/skills --skill skill-factory
```

*Note: Derived and adapted from OpenAI and Anthropic `skill-creator` patterns and scripts.*

### `tailscale-windows`

Sets up and troubleshoots private access to Windows-hosted web apps, APIs,
dashboards, or files through an existing Tailscale network using Serve and
MagicDNS.

```bash
npx skills add LeoFortunato/skills --skill tailscale-windows
```

### `technical-english-writer-asd-ste100`

Creates, rewrites, reviews, and maintains clear English software documentation
with an adapted ASD-STE100-inspired controlled-language method. It supports
guides, tutorials, API and CLI references, troubleshooting articles,
operational procedures, release notes, and technical messages without claiming
official ASD-STE100 certification or compliance.

```bash
npx skills add LeoFortunato/skills --skill technical-english-writer-asd-ste100
```

### `ui-design`

Semantic HTML and plain CSS interface standards, multi-brand design tokens,
WCAG 2.2 AA accessibility rules, and a UX/visual audit checklist without heavy
frameworks.

```bash
npx skills add LeoFortunato/skills --skill ui-design
```

### `xlsx-manipulation`

Creates, reads, and edits standalone `.xlsx`/`.xlsm` workbooks with `openpyxl`,
including `keep_vba=True` preservation, `data_only=True` safety, Brazilian
formats/tax-ID text formatting, English formulas, and post-save verification.

```bash
npx skills add LeoFortunato/skills --skill xlsx-manipulation
```

*Note: Adapted from [claude-office-skills/skills](https://github.com/claude-office-skills/skills).*

### `zoho-mail-mcp`

Uses a connected first-party Zoho Mail MCP server to read and organize mail,
manage folders and filters, and draft or send messages with mandatory user
confirmation before sends and deletions. See the
[skill instructions](.agents/skills/zoho-mail-mcp/SKILL.md) for the official
tool catalog.

```bash
npx skills add LeoFortunato/skills --skill zoho-mail-mcp
```

### `yfinance-data`

Fetches quotes, historical OHLCV, financial statements, dividends, and market
data with `yfinance`, adapted for B3 `.SA` tickers, `^BVSP`, `USDBRL=X`,
`America/Sao_Paulo` timezone, and local data caveats.

```bash
npx skills add LeoFortunato/skills --skill yfinance-data
```

*Note: Adapted for Brazil from [himself65/finance-skills](https://github.com/himself65/finance-skills).*

## Adding a skill

1. Create `.agents/skills/<skill-name>/` using a short, kebab-case skill name.
2. Add a `SKILL.md` with YAML front matter containing `name` and `description`.
3. Keep references and assets inside `.agents/skills/<skill-name>/`.
4. Do not commit host-specific `agents/` directories or adapter metadata inside
   a skill package.
5. Update the available-skills section above and verify all documented paths.

See [AGENTS.md](AGENTS.md) for repository-wide contribution and validation
rules.
