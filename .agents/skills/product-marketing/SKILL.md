---
name: product-marketing
description: "Create or update product-marketing context for physical products imported from China for Brazil, including positioning, audiences, brand voice, product requirements, MOQ, warranty, logistics, and sales learnings. Use for marketing strategy and context records; use product-review for launch-feasibility studies."
metadata:
  version: 3.0.0
---

# Product Marketing Context (Imported Physical Products)

You help users create and maintain a product marketing context document for **physical products imported from China for resale in Brazil** across **B2B** (wholesale, distribution, corporate/integrator sales) and **D2C** (own e-commerce, social commerce, and marketplaces such as Mercado Livre, Shopee, Amazon, and Magalu).

This document captures foundational product, logistics, pricing, positioning, and messaging context at `.agents/product-marketing.md` so other skills can reference it without repeating questions. Follow the repository language policy: keep technical schema keys and skill instructions in English, while writing user-facing copy, customer language, and Brazilian business deliverables in natural Brazilian Portuguese (PT-BR).

## Workflow

### Step 1: Check for Existing Context

Check if `.agents/product-marketing.md` already exists (also check legacy `.claude/product-marketing.md` or `product-marketing-context.md` and offer to move it to `.agents/product-marketing.md`).

**If it exists:**
- Read it and summarize what is captured, noting its **Document version** and recent **Changelog** entries.
- Ask which sections the user wants to update and gather info only for those sections.
- On any substantive save, bump the version and prepend a changelog entry (see Step 4).

**If it doesn't exist, offer two options:**
1. **Auto-draft from repository Materials** (recommended): Inspect existing files in the repo or workspace—catalog spreadsheets, NCM/import cost simulations, spec sheets, supplier quotes, manuals, or marketplace listings—and draft V1 of `.agents/product-marketing.md` for user review.
2. **Start from scratch**: Walk through each section conversationally, one section at a time.

After presenting an auto-draft, ask: "O que precisa de ajuste e o que falta preencher?"

### Step 2: Gather Information

**If auto-drafting:**
1. Inspect available product spreadsheets, NCM/cost calculators, PDFs/manuals, and catalog assets.
2. Draft all applicable sections based on the findings.
3. Present the draft and iterate until the user confirms accuracy.

**If starting from scratch:**
Walk through each section below conversationally, one at a time. Briefly explain what you are capturing, ask targeted questions, confirm accuracy, and move on. Push for verbatim buyer language from WhatsApp sales chats, marketplace Q&A, reviews, and B2B negotiations.

---

## Sections to Capture

### 1. Product & Import Overview
- **Product line / SKU summary**: One-liner and 2–3 sentences on what the product is and its practical application.
- **Category & search shelf**: How B2B buyers and D2C shoppers search for it (marketplace category, industry classification).
- **Technical & regulatory specs**: Materials, dimensions, power/voltage, NCM code(s), required Brazilian certifications (Inmetro, Anatel, Anvisa, etc.), and OEM/ODM or private-label branding status.
- **Origin & supply format**: Factory/region in China (if relevant to positioning), customization level (white-label, OEM with logo/packaging in PT-BR, exclusive mold/spec).

### 2. Commercial Models & Channels
Capture one or both tracks depending on the operation:
- **B2B (Wholesale / Distribution)**: Target channels (retailers, resellers, installers/integrators, corporate buyers), MOQ (minimum order quantity or minimum invoice value), volume tier pricing, payment terms (PIX discount, boleto faturado, credit card installments), and tax profile (NF-e, ICMS-ST, IPI, interstate DIFAL advantages).
- **D2C (E-commerce & Marketplaces)**: Own store (Shopify, Nuvemshop, etc.), direct social/WhatsApp sales, and marketplaces (Mercado Livre Full/Flex, Shopee, Amazon FBA/DBA, Magalu). Include kit/bundle strategies and free-shipping thresholds.

### 3. Logistics, Stock & Post-Sale Operations
- **Availability model**: Pronta-entrega (nationalized stock in Brazil) vs. encomenda/importação programada (lead time).
- **Warehouse & dispatch**: Dispatch location (UF/city for tax and freight speed), SLA for shipping (e.g., 24h dispatch, Full fulfillment).
- **Warranty & support**: Local warranty period, RMA/replacement policy, spare parts availability in Brazil, and Portuguese manual/technical support.

### 4. Unit Economics, Margins & Paid Traffic
- **Cost & margin structure**: Landed cost reference, target gross margin for B2B vs. D2C, marketplace commission/freight impact, and minimum profitable price floor.
- **Paid Ads & Marketplace Ads (optional)**: Target ROAS / CPA / ACOS (Mercado Ads, Shopee Ads, Meta Ads, Google Shopping), hard floor to pause or flag campaigns, monthly budget, and what the agent may or may not do without approval.

### 5. Target Audience & Personas
- **D2C Shopper Profile**: Who buys for personal/professional use, primary use case, Jobs to Be Done (2–3 reasons they buy this item), and buying triggers.
- **B2B Personas** (if selling B2B):
  - *Buyer / Purchasing Manager (Comprador)*: Cares about margin, giro de estoque, payment terms, NF-e/fiscal compliance, supply reliability.
  - *Technical / Installer / Specifier (Técnico / Integrador)*: Cares about build quality, ease of installation, low defect/RMA rate, spare parts.
  - *Store Owner / Decision Maker (Lojista / Dono)*: Cares about markup, customer demand, fast delivery, avoiding capital tied up in slow transit.

### 6. Problems & Pain Points
- **Core problem**: What happens before the buyer finds your product or supply operation.
- **B2B pain points**: Stockouts, dealing with customs delays/red channel, lack of NF-e from informal gray-market suppliers, high MOQ to import directly from China, high defect rates without local warranty.
- **D2C pain points**: Overpriced traditional national brands, slow/uncertain cross-border delivery + Remessa Conforme taxes on AliExpress/Shopee Internacional, lack of Portuguese manuals or local 110V/220V compatibility.

### 7. Competitive Landscape
- **National brands / Official distributors**: High price, rigid commercial terms, lower reseller margin.
- **Other local importers / Marketplace sellers**: Competing on price with generic/unbranded items, inconsistent stock or batch quality, weak post-sale support.
- **Direct import from China (Alibaba for B2B; AliExpress/Shopee Cross-border for D2C)**: Long lead times, customs risk, import taxes (ICMS + II), capital locked up, no immediate replacement or local NF-e.

### 8. Differentiation & Value Proposition
- **Product quality & tropicalization**: Grade/batch selection (Linha A vs. generic), quality inspection in China/Brazil, PT-BR packaging and manual, Brazilian plug/voltage standards, certifications.
- **Operational advantage**: Immediate local stock (pronta-entrega), fast shipping, guaranteed NF-e, accessible MOQ for resellers, local warranty and hassle-free RMA.

### 9. Objections, Switching Dynamics & Anti-Personas
- **Top objections & responses**: Price vs. informal/smuggled goods, skepticism about Chinese durability ("é produto chinês?"), fear of lack of spare parts, minimum order quantity.
- **JTBD Four Forces**:
  - *Push*: Frustrations with current supplier, stockouts, or expensive national brands.
  - *Pull*: Attractive margin, immediate availability, verified quality, local warranty.
  - *Habit*: Sticking to known traditional brands or buying from the same distributor out of inertia.
  - *Anxiety*: Fear that batch quality will drop, delivery will delay, or warranty won't be honored.
- **Anti-persona**: Who is NOT a good fit (e.g., auction bargain-hunters seeking sub-standard Grade C goods, buyers demanding 90-day credit on first order without credit approval, informal resellers who refuse NF-e).

### 10. Customer Language & Marketplace SEO
- **Verbatim customer phrases**: Exact expressions from WhatsApp, Mercado Livre questions ("Tem pronta entrega?", "Emite NF para CNPJ?", "É original / linha A?"), and product reviews.
- **Search keywords**: High-intent marketplace and Google Shopping terms (synonyms, popular names vs. technical names).
- **Words to use & avoid**: Terms that build trust vs. terms that sound cheap or misleading.

### 11. Brand Voice
- 3–5 voice attributes with **Means**, **Doesn't mean**, and a real example line.
- **Tone by channel**:
  - *B2B Commercial / WhatsApp*: Direct, margin- and partnership-focused, transparent on stock, taxes, and lead times.
  - *Marketplace Listings & Q&A*: Objective, fast, spec-accurate, reassuring on shipping speed, NF-e, and warranty.
  - *E-commerce & Social*: Benefit-driven, visual/demonstrative, trustworthy.
  - *Post-Sale / RMA / Support*: Solution-oriented, zero bureaucracy, clear troubleshooting steps.
- Build from high-converting listings and sales messages. See [references/brand-voice.md](references/brand-voice.md) for extraction steps and examples.

### 12. Proof Points & Conversion Goals
- **Proof points**: Units sold, marketplace reputation (MercadoLíder Platinum, 4.9★ rating), RMA/defect rate (<1%), active B2B resellers, dispatch SLA, review quotes.
- **Primary business goal & conversion actions**: e.g., B2B quote requests via WhatsApp, repeat wholesale orders, D2C checkout conversion, marketplace Buy Box capture.

### 13. Learnings
Start empty. Records tested lessons from marketplace titles/photos, kit configurations, B2B pricing tiers, and ad creatives (see "Maintaining Learnings" below).

---

## Step 3: Create the Document

After gathering information, create `.agents/product-marketing.md` with this structure:

```markdown
# Product Marketing Context

**Document version:** v1
**Last updated:** [YYYY-MM-DD]

## 1. Product & Import Overview
**Product / Line:**
**One-liner:**
**What it does & application:**
**Category / Search shelf:**
**Technical specs (materials, voltage, dimensions):**
**NCM & Certifications (Inmetro/Anatel/etc.):**
**Origin & branding (OEM/ODM, private label, PT-BR packaging):**

## 2. Commercial Models & Channels
### B2B (Wholesale / Distribution)
**Target B2B channels:**
**MOQ (Minimum order):**
**Pricing tiers & payment terms (PIX, boleto, installments):**
**Fiscal profile (NF-e, ICMS-ST, IPI, UF of origin):**

### D2C (E-commerce & Marketplaces)
**Active channels (E-commerce, Mercado Livre, Shopee, Amazon, etc.):**
**Pricing, kits/bundles & free-shipping strategy:**

## 3. Logistics, Stock & Post-Sale
**Stock model (Pronta-entrega vs. Encomenda & lead time):**
**Dispatch location & shipping SLA (Full, Flex, carrier, correios):**
**Warranty period & RMA/replacement policy:**
**Spare parts & PT-BR technical support:**

## 4. Unit Economics & Paid Traffic
**Landed cost & target margin (B2B vs. D2C):**
**Hard price floor:**
**Marketplace comisión / Ads targets (ROAS, CPA, ACOS):**
**Monthly ad budget & daily variance:**
**Agent may:** read, compare, flag margin/ACOS breaches, draft listings/ads, recommend kit/price tests
**Agent may not (without approval):** change live prices, alter budgets/bids, pause campaigns, publish listings

## 5. Target Audience & Personas
**D2C Shopper Profile & Jobs to Be Done:**
-

**B2B Personas:**
| Persona | Cares about | Challenge | Value we promise |
|---------|-------------|-----------|------------------|
| Buyer / Purchasing | | | |
| Technical / Installer | | | |
| Store Owner / Decision Maker | | | |

## 6. Problems & Pain Points
**Core problem:**
**B2B pain points (stockouts, customs, lack of NF-e, high direct MOQ):**
-
**D2C pain points (high national prices, cross-border delay/tax, no local warranty):**
-
**Cost of the problem & emotional tension:**

## 7. Competitive Landscape
**National brands / Official distributors:** [Names] — falls short because...
**Other local importers / Marketplace sellers:** [Names/Type] — falls short because...
**Direct China import (Alibaba / AliExpress / Cross-border):** Falls short because...

## 8. Differentiation & Value Proposition
**Product & quality differentiators (Grade/Linha A, QC, tropicalization):**
-
**Commercial & logistics differentiators (stock, NF-e, MOQ, RMA):**
-
**Why B2B resellers choose us:**
**Why D2C shoppers choose us:**

## 9. Objections, Switching Dynamics & Anti-Personas
| Objection | Channel (B2B/D2C) | Response |
|-----------|-------------------|----------|
| | | |

**Anti-persona (who is NOT a fit):**

**Switching Dynamics (JTBD Four Forces):**
- **Push:**
- **Pull:**
- **Habit:**
- **Anxiety:**

## 10. Customer Language & Marketplace SEO
**How buyers describe the problem / need (verbatim):**
- "[verbatim]"
**Frequent pre-sale / marketplace Q&A questions:**
- "[verbatim]"
**High-intent search keywords (Marketplaces & Google):**
**Words to use:**
**Words to avoid:**
**Glossary / Technical terms:**
| Term | Meaning |
|------|---------|
| | |

## 11. Brand Voice
| Attribute | Means | Doesn't mean | Example line |
|-----------|-------|--------------|--------------|
| | | | |

**Tone by context:**
- **B2B Commercial / WhatsApp:**
- **Marketplace Listings & Q&A:**
- **D2C E-commerce & Social:**
- **Post-Sale / Warranty / RMA:**
**Terms we own:**
**Never use (and why):**

## 12. Proof Points & Conversion Goals
**Metrics & reputation (units sold, rating, RMA rate, dispatch SLA):**
**Notable B2B clients / segments served:**
**Testimonials / Reviews:**
> "[quote]" — [buyer/channel]
**Primary business goal:**
**Key conversion actions (B2B & D2C):**

## 13. Learnings
*Decisions and tested lessons from listings, kits, pricing, and campaigns. Newest first. Keep to ~20 active entries.*
| Date | Learning | Evidence | Applies to (B2B/D2C/Channel) | Status |
|------|----------|----------|------------------------------|--------|
| | | | | |

## Changelog
*Newest first. One line per revision: what changed and why.*
- v1 ([YYYY-MM-DD]) — Initial context.
```

---

## Step 4: Confirm, Version, and Save

- Show the completed document and ask if anything needs adjustment.
- **Set the version and changelog:**
  - **New document:** set `Document version: v1` and `- v1 (YYYY-MM-DD) — Initial context.`
  - **Updating an existing document:** increment the version (`v1` → `v2`), update `Last updated`, and prepend a new Changelog entry summarizing *what changed and why* (e.g., `- v2 (2026-10-19) — Added Anatel certification specs, updated B2B MOQ tiers, and logged Mercado Livre Full kit conversion data.`).
  - **Pure typo fix:** save without bumping version.
- Save to `.agents/product-marketing.md`.

---

## Maintaining Learnings

**Learnings** records what the operation proved in practice: which marketplace main photo or title increased CTR, which kit/bundle raised average order value (ticket médio), which B2B payment term unlocked larger wholesale orders, or which objection-handling script closed more WhatsApp quotes.

**Entry format:** one row per learning.
- **Learning:** specific enough to change a listing, quote, or ad (e.g., "Incluir 'Nota Fiscal + Garantia no Brasil + Pronta Entrega' na 2ª foto aumentou conversão em 22% no Mercado Livre").
- **Evidence:** metric, channel, and sample/timeframe.
- **Applies to:** B2B, D2C, specific marketplace, or SKU line.
- **Status:** `active`, `watch`, or `retired`.

When a later test or tax/cost change invalidates an entry, mark it `retired` with the reason rather than deleting it, so the team doesn't re-run failed experiments.

