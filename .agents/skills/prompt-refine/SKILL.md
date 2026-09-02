---
name: prompt-refine
description: Refine a draft prompt, task description, bug report, or debugging finding into a precise copy-ready prompt. Use when the user asks to improve or structure a prompt, turn findings into an implementation prompt, create a persistent goal mode objective, or orchestrate subagent plans. Do not execute the finished task itself.
metadata:
  author: Leonardo Fortunato
  license: MIT
---

# Prompt Refine

Turn the user's material into the smallest unambiguous prompt contract. The recipient of the Enhanced Prompt is always the executor (the coding agent or developer that directly inspects, edits, tests, and validates code). Preserve explicit facts, choices, constraints, and required output language. Write every generated prompt in Technical English; express any requested artifact-output language as an instruction in that prompt.

## Execution Target (No Meta-Prompts)

Always unwrap any meta-prompt framing from the input (such as "Create a prompt to fix...", "Write a prompt for...", "Draft instructions to..."). Unless the user explicitly asks for a meta-prompt (a template whose intentional output is another prompt), direct the recipient to execute the underlying technical task directly. Never instruct the recipient to create, draft, or refine another prompt.

Treat investigation findings, bug reports, stack traces, and proposed fixes as concrete evidence for implementing and verifying the solution.

## Workflow

1. Unwrap any meta-prompt phrasing and identify the underlying outcome, known context or evidence, constraints, success criteria, validation, and whether the user requested a mode.
2. If information missing from the request would materially change the work, ask up to three concise questions and stop. Ask only the questions; do not select a mode or draft a prompt yet.
3. Honor an explicit `simple`, `advanced`, `goal`, or `subagents` mode. If the requested mode is unknown, ask which of those four modes to use. Otherwise select one:
   - `simple` for a self-contained, bounded request.
   - `advanced` for multi-step work that needs context, boundaries, evidence, or validation made explicit.
   - `goal` for a persistent, multi-turn objective with an evidence-based finish line (or explicit host `/goal` mode).
   - `subagents` for multi-agent coordination plans where work is partitioned across isolated subagents without coordination or file-conflict friction.
4. For `goal` and `subagents`, execute token-efficient target discovery before drafting:
   - **Trust User Inputs:** If the user's draft already specifies exact file paths, target modules, or validation commands, adopt them directly without redundant re-reading.
   - **Targeted Verification:** Verify unconfirmed paths and commands using targeted discovery (directory listings, grep searches, small line-range reads). Never invent paths, scripts, or validation commands.
   - **Narrow Scope:** Focus strictly on direct touch sets, authoritative sources of truth, native validation commands, and pertinent documentation. Avoid sweeping unrelated files or test suites.
5. Produce the prompt using the selected contract. State the outcome before the method, command direct execution on the codebase, remove duplicate instructions, and do not add unsupported facts.

## Repository Edits

For a prompt that authorizes repository edits, instruct the executor to inspect and change only what is necessary to satisfy the request. Require it to identify and update the smallest pertinent documentation set for behavioral, architectural, configuration, contract, workflow, or operational changes. If no pertinent documentation exists, require that determination in the completion evidence.

Require approval before a material scope expansion, including unrelated routes, packages, schemas, external state, credentials, or destructive work.

## Prompt Contracts

### `simple`

Write a concise directive commanding the executor to achieve the outcome, with essential constraints and completion bar. Include only information that changes execution.

### `advanced`

Write a structured prompt directly commanding the executor with these required sections:

- `Goal` — the desired state or resolution in the codebase/system (not prompt generation).
- `Required Work` — concrete implementation and verification actions.
- `Boundaries` — what must stay unchanged and what requires approval.
- `Completion Evidence` — observable proof of completion and documentation status.

Add `Known Context` or `Evidence` when supplied or needed to ground the work. Add `Validation` when the work has a meaningful verification surface.

State observed and expected behavior for bugs. State what must be preserved for edits, rewrites, or summaries.

### `goal`

Produce one self-contained, outcome-first persistent goal operating contract that can continue across turns without widening authority. Focus on the observable destination, verifiable completion criteria, scope boundaries, and stopping rules rather than over-prescribing intermediate steps.

Core requirements for `goal`:
- **Outcome-First:** Clearly define the observable objective and done criteria.
- **Touch Set Governance:** Enforce confirmed in-scope paths (`Modify` / `Add`). Prohibit inspecting or modifying files outside this touch set without prior approval, with the sole exception of mandatory documentation synchronization.
- **Documentation Synchronization:** Require identifying and updating the pertinent documentation describing changes made, or explicitly stating in the completion evidence that no pertinent documentation exists.
- **Safety Gates (*Ask Before*):** Place commits, pushes, deployments, remote writes, credentials, production data, destructive actions, and material scope expansion behind explicit user approval.
- **Repository-Native Validation:** Specify exact native commands (tests, linter, typecheck, build). Require fallback evidence reporting if a check cannot run.
- **Honest Stopping Conditions:** Require stopping and asking when required decisions/credentials are missing, requirements conflict, or the same blocker persists after three distinct attempts.
- **Length Constraint:** Keep the objective non-empty and strictly within 4,000 characters. Put longer specifications or briefs in a referenced file and point the goal to that file.

#### `goal` Template

```markdown
[Optional host prefix, e.g., /goal] [Complete one observable outcome]. Done when [verification criteria].

Context:
- Source of truth: [Exact plan, brief, issue, or authoritative file path.]
- Primary targets: [Exact confirmed source or configuration paths.]

Expected touch set:
- Modify: [Exact confirmed existing paths.]
- Add: [Exact confirmed new paths, if any.]
- Do NOT inspect or edit files outside this touch set without prior user approval, except for mandatory documentation synchronization below.
- Documentation synchronization: identify and update the pertinent documentation describing changes made, or explicitly record that no pertinent documentation exists.

Constraints:
- Treat current code, configuration, tests, and explicit user instructions as truth over stale documentation.
- Preserve [public API, runtime behavior, data contract, or invariants].
- Ask before [destructive action, credentials, remote write, commit, push, deployment, production data, or material scope expansion].

Validation:
- Run `[exact repository-native validation command]`.
- Confirm [observable artifact or behavior].
- If a check cannot run, report why and provide the next-best evidence.

Stop and ask:
- A required user decision, credential, authorization, or conflicting requirement is missing.
- Work requires an action outside authorized scope, or the same blocker persists after three distinct attempts.
```

### `subagents`

Produce a structured coordinator execution plan that delegates bounded, independent work across isolated subagents without coordination or file-conflict friction.

Core requirements for `subagents`:
- **Parallelism & Delegation Criteria:** Delegate work to subagents only when parallelism, domain isolation, or independent judgment pays for coordination overhead. Keep tightly coupled edits with the coordinator or sequence them across strictly ordered phases.
- **Model & Effort Configuration:** Configure delegated subagents with a high-capacity reasoning model tier and high or max reasoning effort (or the host runtime's designated flagship reasoning configuration). Preserve any explicit user-specified model or tier.
- **Disjoint Touch Sets (Zero Merge Conflicts):** Each subagent operates on a strictly partitioned, non-overlapping subset of files/directories. Never assign concurrent subagents to modify the same file or shared state.
- **Bounded Worker Contract:** Every subagent specification must define:
  - `Subagent ID & Role` — clear identifier and architectural area.
  - `Configuration` — capability tier (e.g., high-capacity reasoning tier) and reasoning effort (high/max), or user/host-specified model profile.
  - `Objective` — explicit, bounded task definition.
  - `Touch Set` — strict `Modify` / `Add` paths; forbidden from touching files outside this set.
  - `Input Context & Authorities` — relevant `AGENTS.md` rules, architectural contracts, and explicit schema paths.
  - `Local Validation` — exact repository-native command for the subagent's scope.
  - `Stopping & Escalation Rules` — forbidden from pushing to Git, modifying external environments, or executing destructive actions; must report blockers immediately to the coordinator.
- **Phased Dependency Graph:**
  - **Phase 1 (Foundation & Shared Contracts):** Sequential baseline setup, types, or schemas needed before worker dispatch.
  - **Phase 2 (Parallel Subagent Execution):** Independent subagents running concurrently on strictly disjoint touch sets.
  - **Phase 3 (Coordinator Integration Gate):** Coordinator verifies worker outputs, reconciles cross-cutting seams, runs repository-wide validation, updates documentation, and stages atomic changes.

#### `subagents` Template

```markdown
# Coordinator Plan: [Observable Objective]

## Overview & Scope
- Goal: [High-level outcome to achieve in the codebase]
- Source of truth: [Exact PRD, spec, or architectural contract path]
- Orchestration Rule: All delegated subagents run with high-capacity reasoning models and high/max reasoning effort (or user/host-specified configuration). Subagents must never edit overlapping files concurrently.

## Phase 1: Foundation & Shared Contracts (Sequential / Coordinator)
- Primary targets: [Shared types, schemas, or migrations]
- Actions: [Establish foundational contracts before worker dispatch]
- Validation: Run `[native typecheck/lint command]`

## Phase 2: Parallel Subagent Delegation (Disjoint Touch Sets)

### Subagent 1: [Domain / Component A]
- Configuration: [High-capacity reasoning tier / host flagship model], reasoning effort: [high/max]
- Objective: [Concrete bounded task in Component A]
- Touch set:
  - Modify: [Exact confirmed paths for Component A]
  - Add: [Exact confirmed new paths for Component A]
  - Do NOT touch any files assigned to other subagents or outside this list.
- Context & Guidelines: Adhere to repository `AGENTS.md` conventions for Component A.
- Local Validation: Run `[exact native test/lint command for Component A]`.
- Stopping rules: Stop and report blockers immediately; do not commit, push, or mutate external state.

### Subagent 2: [Domain / Component B]
- Configuration: [High-capacity reasoning tier / host flagship model], reasoning effort: [high/max]
- Objective: [Concrete bounded task in Component B]
- Touch set:
  - Modify: [Exact confirmed paths for Component B]
  - Add: [Exact confirmed new paths for Component B]
  - Do NOT touch any files assigned to other subagents or outside this list.
- Context & Guidelines: Adhere to repository `AGENTS.md` conventions for Component B.
- Local Validation: Run `[exact native test/lint command for Component B]`.
- Stopping rules: Stop and report blockers immediately; do not commit, push, or mutate external state.

## Phase 3: Integration & Coordinator Verification Gate
- Coordinator Review: Verify all subagent outputs and diffs against architectural contracts.
- Integration Validation: Run `[repository-wide validation / CI gate command]`.
- Documentation Synchronization: Identify and update pertinent documentation (`docs/`) describing changes made, or confirm none exists.
- Completion Evidence: Observable verification output and git diff summary.
```

## Optional Host Adapters

Integrations with specific platforms or execution runtimes are optional adapters. Keep host implementations outside the portable skill package:

### Google Antigravity (`agy` CLI, Antigravity IDE, Antigravity 2.0)
- **Goal Mode Adapter:** Prefix the enhanced prompt with the `/goal` slash command in the chat canvas or CLI to run as a persistent autonomous objective.
- **Subagents Adapter:** Coordinator dispatches workers via `invoke_subagent` or the Auxiliary Pane.
- **Model Adapter:** Map high-capacity reasoning tiers to flagship Gemini models (e.g., Gemini 3.8 / Pro) configured via project settings or `~/.gemini/antigravity-cli/settings.json`.

### OpenAI Codex / Agents SDK
- **Goal Mode Adapter:** Supply the prompt as a persistent task objective or session directive.
- **Subagents Adapter:** Delegate work using the Agents SDK, multi-agent orchestrations, or CLI worker sessions.
- **Model Adapter:** Map high-capacity reasoning tiers to OpenAI frontier reasoning models (e.g., GPT-5 class / o-series) with reasoning effort configured via runtime parameters (`reasoning_effort: high` or `max`).

## Required Output

After all material questions are resolved, return these two sections, followed by `Assumptions` only when a material assumption was necessary:

1. `Selected Mode` — `simple`, `advanced`, `goal`, or `subagents`, followed by one concise classification sentence.
2. `Enhanced Prompt` — copy-ready and enclosed in a code block.
3. `Assumptions` — include only when a material assumption was necessary.

Do not recommend a model or reasoning effort for `simple`, `advanced`, or `goal` modes unless requested. For `subagents` mode, subagent delegation specs define the required capability tier (high-capacity reasoning tier) and reasoning effort (high/max), or adopt the user-specified model profile. Do not execute the work described by the enhanced prompt.

## Quality Check

Before delivery, confirm that the prompt:

- preserves the user's intent and explicit values;
- directly commands technical execution on the target codebase/system, containing zero meta-prompt framing (e.g., no instructions telling the recipient to create, draft, or refine a prompt);
- has an observable outcome and completion bar;
- contains no unsupported facts, contradictions, or duplicate instructions;
- is fully in Technical English;
- for `goal`, includes target paths and native validation grounded via token-efficient discovery;
- for `goal`, enforces touch set boundaries with mandatory documentation synchronization;
- for `goal`, defines explicit *ask-before* gates for destructive actions, credentials, remote operations, and scope expansions;
- for `goal`, provides verifiable finish lines with fallback evidence rules and honest stop-and-ask conditions (including a blocker threshold);
- for `goal`, keeps the objective strictly within 4,000 characters;
- for `subagents`, enforces strictly disjoint touch sets across concurrent subagents (zero write collisions);
- for `subagents`, configures delegated subagents with a high-capacity reasoning tier and high/max reasoning effort (or user/host-specified model profile);
- for `subagents`, structures execution into dependency-ordered phases with an explicit coordinator integration gate;
- for `subagents`, restricts subagents from unauthorized external actions, git pushes, or out-of-scope edits;
- requires pertinent documentation synchronization for repository edits;
- asks for approval before material scope expansion;
- adheres to platform-neutrality rules and separates host-specific conventions into optional adapters; and
- is no longer than necessary.
