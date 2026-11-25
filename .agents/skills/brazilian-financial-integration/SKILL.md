---
name: brazilian-financial-integration
description: "Implement or review Brazilian payment and banking integrations, including boleto, Pix, installments, CPF/CNPJ validation, BRL handling, and banking APIs. Use for financial integration work, not general finance calculations or spreadsheet reconciliation."
---

# Brazilian Financial Integration Skill

## Overview

This skill provides patterns for integrating Brazilian financial systems and payment methods. It covers Boleto bank slip generation, PIX instant payments, installment plans (parcelamento), Brazilian tax ID validation, and banking API integrations.

## When to Use This Skill

- Implementing Boleto bank slip generation and barcode/linha digitável math
- Integrating PIX instant payment system (Cob/CobV, QR Codes, webhooks)
- Creating installment payment plans (parcelamento with Price Table or interest-free)
- Validating CPF/CNPJ tax identification numbers
- Integrating with Brazilian banking APIs (Banco do Brasil, etc.)
- Handling Brazilian currency (BRL) and date formats

## Core Concepts

### Brazilian Payment Methods

1. **Boleto Bancário** (Bank Slip): Paper or digital payment slip with standard 44-digit barcode, linha digitável (47-48 digits), due dates, and compensation rules.
2. **PIX** (Instant Payment): Real-time 24/7 payment via EMV QR Code (dynamic Cob/CobV or static) and webhook notification handling.
3. **Parcelamento** (Installments): Split payments over multiple months with Price Table compound interest or interest-free schedules.
4. **CPF/CNPJ**: Brazilian individual (11 digits) and corporate (14 digits) tax IDs with official check digit algorithms (modulo 11).

## Modular Reference Guides (`references/`)

Detailed implementation patterns and code are partitioned into references:

| Document | Scope |
|---|---|
| [`references/cpf-cnpj-e-moeda.md`](references/cpf-cnpj-e-moeda.md) | Validation algorithms for CPF/CNPJ (mod 11) and BRL currency formatting helpers. |
| [`references/boleto-bancario.md`](references/boleto-bancario.md) | Boleto entity, barcode generator (Interleaved 2 of 5), linha digitável, DB schema, and endpoints. |
| [`references/pix-e-bb-api.md`](references/pix-e-bb-api.md) | PIX Cob/CobV generation, QR Code EMV TLV parser, Banco do Brasil OAuth2 API adapter, and webhooks. |
| [`references/parcelamento-juros.md`](references/parcelamento-juros.md) | Installment calculations with Price Table (compound interest), interest-free schedules, and schemas. |
| [`references/testes-e-armadilhas.md`](references/testes-e-armadilhas.md) | Automated testing strategy, common banking pitfalls (due dates on weekends, rounding errors). |

## Quick Execution Workflow

1. **Tax ID Verification:** Always validate and clean CPF/CNPJ before persisting or calling bank APIs.
2. **Financial Precision:** Use `Decimal` (never `float`) for all monetary values and interest rates.
3. **Bank APIs:** Ensure mTLS and OAuth2 tokens are cached properly with expiry refresh.
4. **Invocation:** Follow the skill discovery and invocation rules of the current environment. Platform-specific metadata in `agents/` is optional and does not change this workflow.
