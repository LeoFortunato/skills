---
name: dsh-find-simplifications
description: "Find non-obvious codebase simplification candidates, audit speculative or dead surfaces, evaluate hand-rolled code against dependencies and platform builtins, write structured simplification proposals, or consolidate superseded architectural decisions."
metadata:
  author: Leonardo Fortunato
  license: MIT
  source: https://github.com/deepseek-ai/deepseek-harness
---

# Codebase Simplification Guide

Transform open-ended "find things to simplify" requests into evidence-backed, actionable proposals and cleanups that remove or collapse unnecessary surface area. Base conclusions on verifiable call-site evidence, maintain architectural invariants, and prioritize high-value structural simplifications over superficial churn.

---

## 1. Start With Repository Context

Before evaluating code for removal or simplification:

- **Consult Repository Conventions:** Read `AGENTS.md` and the project's canonical instructions and workflow standards.
- **Identify Intentional Architecture:** Check existing architectural documentation, domain models, ADRs, design specifications, and active plans.
- **Protect Deliberate Seams:** Treat documented boundaries (e.g. shared contract packages, worker runtimes, isolated domain modules, or multi-provider abstractions) as intentional by default. Do not propose collapsing intentional architectural seams without explicit evidence and user alignment.
- **Treat Working Code as Baseline:** If code looks complex, verify whether it protects an operational invariant, concurrency constraint, or security boundary before proposing changes.

---

## 2. What Counts As A Strong Simplification Candidate

A strong simplification removes, collapses, or demotes real code with demonstrable proof that its maintenance cost outweighs its value:

- **Zero Production Consumers:** Public methods, types, helper utilities, event handlers, CLI flags, or configuration options with no callers in production code.
- **Test-Only Consumers:** Code and interfaces that exist solely to satisfy tests pinning non-load-bearing or speculative behavior.
- **Mirrored Representations:** Multiple data structures, DTOs, or state objects mirroring the exact same underlying facts across different layers.
- **Unused Interface Methods:** Abstract interfaces or seams where implementations are forced to write boilerplate methods that no consumer ever invokes.
- **Speculative Generality:** Unused extensibility hooks, speculative multi-tenancy or session flags, unused plugin registries, or configurability knobs with no product owner.
- **Hand-Rolled Code vs Platform Builtins / Dependencies:** Custom implementations of utilities (parsers, serializers, retry loops, deep clones, glob matchers) where standard platform builtins (such as Node.js / Web APIs like `structuredClone`, `URL`, `crypto`) or established workspace dependencies already provide a robust, tested solution.
- **Net Deletion Value:** Significant reduction in total lines of code, dedicated test suites, and ongoing maintenance burden after accounting for residual glue.

> [!WARNING]
> **Thin Candidates to Reject:**
> Avoid superficial changes such as deleting one typo, running a linter without call-site verification, renaming variables without behavioral gain, or flagging "this looks complex" without proof of dead paths or unnecessary duplication.

---

## 3. Survey Broadly Across Architectural Domains

When surveying a codebase for simplifications, examine distinct architectural domains systematically:

1. **Domain Logic & State Machines:** Lifecycle transitions, state synchronization, redundant caching, and obsolete state flags.
2. **Boundary & Contract Layers:** Request/response schemas, DTOs, generated contract modules, and boundary validation schemas.
3. **UI & Presentation Components:** Duplicate component state, redundant wrappers, dead props, and obsolete presentation helpers.
4. **Server, API & Runtime Boundaries:** Route handlers, middleware, RPC endpoints, and runtime isolation wrappers.
5. **Tooling, Scripts & CI:** Duplicated shell scripts, obsolete fixtures, unreferenced test helpers, and static inventory files.

Start with areas having the highest net-deletion potential and complex lifecycle machinery.

---

## 4. Audit Trust and Lifecycle Boundaries

Evaluate defensive mechanisms and async state management:

- **Trust Boundaries:** Differentiate internal same-process calls from external boundaries. Internal typed module calls can safely pass immutable/readonly references; external boundaries (HTTP requests, user inputs, database/storage payloads, third-party webhooks) require strict schema validation (e.g. Zod). Remove redundant internal re-validation when the boundary is already secured.
- **Lifecycle & Concurrency State:** Map readiness promises, cancellation tokens, abort signals, and boolean state flags to distinct owners. When multiple flags mirror the same settlement or liveness state, collapse them into a single lifecycle controller.
- **Preserve Critical Invariants:** Do not remove machinery that protects transactional rollbacks, error containment, worker isolation, or graceful shutdown.

---

## 5. Evaluate Hand-Rolled Code vs Platform Builtins

Introducing standard platform builtins or leveraging existing workspace dependencies is a valid simplification strategy:

1. **Compare Surface Area:** Verify the exact surface covered by the builtin or dependency against the hand-rolled implementation.
2. **Check Platform Support:** Prefer native platform features available at the project engine floor (e.g. Node.js built-in APIs, Web Standard APIs) over adding third-party packages.
3. **Calculate Net Deletion:** Weigh deleted implementation lines + deleted dedicated tests + deleted maintenance overhead against any remaining integration glue.
4. **Preserve Domain Specifics:** Ensure any critical custom edge cases or error handling are cleanly preserved.

---

## 6. Prove Or Reject Each Candidate

Classify consumers before proposing any removal:

| Corpus Classification | Description & Examples |
| :--- | :--- |
| **Production Corpus** | Core application source (`src/`, packages, apps), entrypoints, runtime scripts, active configs |
| **Non-Production Corpus** | Unit/integration tests, documentation, mock fixtures, test snapshots |
| **Ambiguous Corpus** | Example files, smoke test scripts, operational CLI helpers |

### Verification Steps
1. **Search Thoroughly:** Use `rg` to find exact identifiers, method calls (`.methodName(` and `methodName(`), dynamic keys, and wire strings across the entire repository.
2. **Inspect Call Sites:** Read every call site to distinguish active usage from legacy references or test mocks.
3. **Reject or Downgrade When:**
   - Active production callers exist and removal represents a product feature decision rather than a cleanup.
   - The complexity is explicitly required by an approved architectural decision or security contract.
   - Removal causes broad churn without reducing interface complexity or maintenance cost.
   - The idea is minor; use an inline `TODO(...)` instead.

---

## 7. Documenting Simplifications

### Structured Simplification Proposals
For durable proposals requiring review, create a clear design plan or architectural proposal with this structure:

- **Title:** Action-oriented heading (e.g., `Consolidate redundant session lifecycle controllers`).
- **Status:** `proposed` | `accepted` | `implemented`.
- **Problem:** Cite the affected files, identify dead or redundant abstractions, and provide caller evidence separating production from tests/docs.
- **Proposal:** Specify exact symbols, files, tests, and documentation to remove, collapse, or rehome.
- **Trade-offs & Counterarguments:** Explain what capability is surrendered and why the simplified approach is superior.
- **Acceptance Criteria & Verification:** Observable behaviors, verification commands, and test expectations.
- **Risks & Invariants:** Boundary impacts, migration considerations, and preserved invariants.

### Inline Notes
For minor, localized cleanups that do not require an architectural document, add targeted inline comments:

- Use stable, searchable tags: `TODO(scope): explanation` or `FIXME(scope): explanation`.
- State why it is safe to revisit and the specific action required.
- Do not use inline comments for speculative grievances or major design changes.

---

## 8. Clean Up Superseded Decisions & Tests

When implementing simplifications:

- **Update Architectural Records:** If an existing plan or ADR is superseded, update or consolidate the decision history. Transfer critical rationale, historical lessons, and active constraints to the surviving document.
- **Cleanly Remove Obsolete Tests:** When dead code, routes, or modules are removed, cleanly delete their associated tests.
- **Avoid Tombstone Tests:** Do not leave "tombstone tests" asserting that deleted code or endpoints remain absent, unless that absence is an explicit public security or API contract (e.g. asserting `404 Not Found` or `410 Gone` on a deprecated public API).
