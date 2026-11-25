---
name: portal-tool-cards
description: "Governance and engineering guide for a static/SSR project portal dashboard. Use for creating, classifying, and maintaining tool and dashboard cards (`card.json`), lifecycle stages, backend catalog engine, server routing, and automated verification."
---

# Portal Tool Cards & Dashboard Governance

This skill is the reference guide for registering, maintaining, and governing cards and projects in a local SSR project portal (for example `<portal-dir>/scripts/serve.py` and `scripts/catalog.py`). It covers the `card.json` descriptor contract, classification taxonomy (dashboards vs tools), lifecycle stages (`em_desenvolvimento` and `finalizado`), server rendering, security boundaries, and automated verification.

Inspect the target repository's portal directory and card contract documentation (when present) before registering or modifying cards.

---

## 1. Project Taxonomy: Dashboards vs. Ferramentas (Tools)

Projects are classified by nature and purpose through the `category` field in `card.json`:

### Dashboard (`category: "dashboard"`)
- **Primary Goal:** Observability, visual analytics, indicator tracking, and decision support.
- **User Role:** Reader / Analyst. Explores charts, KPIs, summaries, and feasibility studies.
- **Input / State:** Consumes structured, pre-aggregated data (e.g., `dashboard.json`, curated market studies).
- **Outputs:** Visual charts, metric cards, analytical tables. Any downloadable report or CSV snapshot is secondary to the visual representation.
- **Typical Examples:** Financial cycle dashboards, consolidated product/market research portals.

### Ferramenta (`category: "ferramenta"`)
- **Primary Goal:** Operational task execution, interactive calculation, or process automation.
- **User Role:** Operator / Executor. Supplies active operational inputs to produce actionable work outputs.
- **Input / State:** Transient inputs provided at runtime (e.g., spreadsheets uploaded in browser, fiscal XMLs, tax parameters, local directories).
- **Outputs:** Direct work artifacts: generated batch XML files, calculated selling prices and margins, completed billing spreadsheets, downloaded process files.
- **Typical Examples:** Fixed-cost calculators, import simulators, XML converters, billing tools, desktop automation packages.

### Related studies within a dashboard
- Keep one project card when product, category, and sourcing studies support the same business decision and project owner. Add their pages to the existing dashboard instead of registering overlapping cards.
- Give substantial substudies direct links from the dashboard; use `related_links` when they should also be reachable from the portal card.
- Publish only the pages and static assets needed for consultation. Keep research notes, source records, and internal data outside `publish` unless a specific public file is required.
- Set the dashboard's lifecycle stage from the overall project state; a sub-study does not need a separate card or lifecycle badge.

---

## 2. Lifecycle Stages: "Em desenvolvimento" and "Finalizado"

The maturity of a project is explicitly declared via the `stage` field in `card.json`:

- **`stage: "em_desenvolvimento"`**: The project is under active development, prototyping, fiscal/business review, or internal testing. Renders the `<small class="badge badge-stage stage-dev">Em desenvolvimento</small>` badge (amber/gold style).
- **`stage: "finalizado"`**: The project is stable, verified, and ready for routine operational use. Renders the `<small class="badge badge-stage stage-finished">Finalizado</small>` badge (clean, subtle green style).
- **Compatibility:** If `stage` is omitted, the catalog engine infers `stage: "em_desenvolvimento"` if `prototype: true`, otherwise defaults to `stage: "finalizado"`.

---

## 3. Ready-to-Copy Templates

Templates with validated default values live in `assets/`:

1. **[assets/dashboard-card.json](assets/dashboard-card.json)**: Web dashboard template (`type: "web"`, `category: "dashboard"`).
2. **[assets/web-card.json](assets/web-card.json)**: Web operational tool template (`type: "web"`, `category: "ferramenta"`).
3. **[assets/local-card.json](assets/local-card.json)**: Local application/automation template (`type: "local"`, `category: "ferramenta"`).

When adapting a template:
- Write `name` and `description` in the portal's target language (commonly natural Brazilian Portuguese).
- Set `company` to the configured brand or organization slug accepted by the portal's catalog schema.
- Set `category` to `"dashboard"` or `"ferramenta"`.
- Set `stage` to `"em_desenvolvimento"` or `"finalizado"`.
- Set `entry` and `publish` to the project's actual entry point and public assets (relative to `card.json`).
- For local tools, set `download` to an existing `.zip`, `.exe`, or `.msi` distribution file (never create builds during registration) and provide clear `instructions`.

---

## 4. Descriptor Field Specification

Place one UTF-8 `card.json` in the project directory under the repository's configured solution folders (e.g., `ferramentas-web/`, `automacoes/`, `progress/`, or `analises-e-planilhas/`).

| Field | Requirement | Allowed values / limits | Purpose |
| :--- | :--- | :--- | :--- |
| `name` | Required | String (1–160 chars) | Title shown on the card. |
| `description` | Required | String (1–2000 chars) | Summary of capabilities and usage. |
| `company` | Required | Configured organization/brand slug | Scopes styling, logo, and brand name. |
| `type` | Required | `"web"` \| `"local"` | Deployment target (browser vs desktop package). |
| `category` | Optional (`"ferramenta"`) | `"dashboard"` \| `"ferramenta"` | Conceptual classification. |
| `stage` | Optional (`"finalizado"`) | `"em_desenvolvimento"` \| `"finalizado"` | Maturity lifecycle badge. |
| `status` | Optional (`"active"`) | `"active"` \| `"inactive"` | Active placement vs deactivated tools view. |
| `order` | Optional (`100`) | Integer (`0` to `100000`) | Sorting precedence within its catalog section. |
| `publish` | Required | Array (1–256 relative paths) | Explicitly allowed public assets. |
| `entry` | Required for `web` | Relative path to `.html` | Entry point covered by `publish`. |
| `download` | Required for `local` | Relative path to package | Existing installer/archive in `publish`. |
| `instructions` | Required for `local` | Plain text (1–6000 chars) | Step-by-step installation instructions. |
| `prototype` | Optional (`false`) | Boolean | Legacy flag; maps to `em_desenvolvimento` if true. |
| `related_links` | Optional (`[]`) | Array (up to 20 objects) | Submodules with `name`, `path`, and optional `prototype`. |

---

## 5. Portal Navigation & Layout

The portal is a server-rendered (SSR) plain HTML/CSS application without client-side JavaScript. Navigation items load distinct pages:

| Section | Route | Predicate | Purpose |
| :--- | :--- | :--- | :--- |
| **Dashboards** | `/dashboards/` | `status == "active"` and `category == "dashboard"` | Analytical views, financial metrics, and market studies. |
| **Ferramentas** | `/ferramentas/` | `status == "active"`, `category == "ferramenta"`, `type == "web"` | Interactive operational web tools and calculators. |
| **Ferramentas locais** | `/ferramentas-locais/` | `status == "active"` and `type == "local"` | Downloadable desktop tools, packages, and browser extensions. |
| **Ferramentas desativadas** | `/ferramentas-desativadas/` | `status == "inactive"` | Inactive catalog items; access links preserved. |
| **Guia de acesso** | `/guia-de-acesso/` | Static guide | Access instructions, LAN configuration, and help. |

`/` and `/index.html` serve as aliases to `/dashboards/`.

---

## 6. Security Boundaries

> **Critical Security Protocol:**
> 1. **Never publish raw roots, private files, or secrets:** Never include `.env`, spreadsheets (`.xlsx`, `.csv`), fiscal XMLs/PDFs, Python scripts, or private data folders in `publish`.
> 2. **Explicit declarations only:** A directory in `publish` exposes only static `.html`, `.css`, `.js`, image, and font files. Configuration files (`.json`, `.md`, `.txt`) must be declared individually.
> 3. **Path resolution safety:** Every path resolves strictly inside the owning project. Traversal (`..`), junction escapes, and absolute paths are rejected.
> 4. **No dynamic builds:** Local tools MUST use an existing pre-built distribution artifact. Never trigger builds, ZIP creation, or installer execution during card registration.

---

## 7. Verification & Quality Assurance

Run the portal's verification suite and skill checks after modifying descriptors, catalog logic, or styles:

```bash
# 1. Run portal integration and security verification (adapt <portal-dir> to repo path)
python <portal-dir>/scripts/verify_catalog.py

# 2. Validate skill format and assets
python .agents/skills/skill-factory/scripts/quick_validate.py .agents/skills/portal-tool-cards

# 3. Check Python syntax
python -m py_compile <portal-dir>/scripts/catalog.py <portal-dir>/scripts/serve.py <portal-dir>/scripts/verify_catalog.py

# 4. Check git diff for whitespace and hygiene
git diff --check
```
