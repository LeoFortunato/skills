---
name: prompt-refine
description: Refine a draft prompt, task description, bug report, debugging finding, or existing failing prompt into a concise, copy-ready prompt contract across `simple`, `advanced`, `goal`, and `subagents` modes. Use when the user asks to improve, structure, or tighten a prompt, turn debug findings into an implementation prompt, write a persistent `/goal` objective, or plan parallel subagent work. Do not execute the finished task itself.
metadata:
  author: Leonardo Fortunato
  license: MIT
---

# Prompt Refine

Turn the user's material into the smallest unambiguous, copy-ready prompt contract. The recipient is always the executor (coding agent or developer), never another prompt writer.

Write every generated prompt in Technical English. Preserve explicit facts, constraints, and any requested artifact-output language as an instruction inside that prompt.

## Core Principles

- **Direct execution (no meta-prompts):** Unwrap meta-framing ("Write a prompt to fix...", "Draft instructions for..."). Command the underlying technical work directly unless the user explicitly asks for a meta-prompt template.
- **Causal minimalism:** Include only instructions that change execution. Omit legacy defensive boilerplate (`"be concise"`, `"think step by step"`, blanket bans on reading files, arbitrary retry caps, or standing repo conventions already defined in `AGENTS.md` / `GEMINI.md`).
- **Outcome first, verify last:** State the desired end state before any method, and close with concrete verification criteria or commands.
- **Positive imperatives and intent:** State what to do rather than long lists of negative rules. Briefly explain *why* for non-obvious constraints so reasoning models generalize cleanly.
- **Zero unresolved placeholders:** Never leave `[paste here]` or `[exact command]` brackets in the final prompt. Resolve via discovery, ask first if material, or state a safe assumption.
- **Grounded context:** Reference stable files (`AGENTS.md`, specs, schemas) by exact repo-relative path instead of pasting their contents.

## Workflow

1. **Unwrap and analyze:** Identify the intended outcome, known context or evidence (observed vs. expected behavior for bugs), invariants/constraints, verification surface, and any requested mode. If improving an existing prompt with failure traces, preserve its structure and make the smallest targeted repair.
2. **Resolve material gaps:** If missing information would materially change scope, safety, or output, ask 1–3 concise questions and stop. Do not pick a mode or draft the prompt yet.
3. **Select mode:** Honor an explicit `simple`, `advanced`, `goal`, or `subagents` mode (ask if an unknown mode is requested). Otherwise select one:
   - `simple` — bounded, self-contained task with an obvious finish line.
   - `advanced` — multi-step work needing explicit context, boundaries, evidence, or verification.
   - `goal` — persistent, multi-turn autonomous objective with an evidence-based finish line. Read [references/goal.md](references/goal.md).
   - `subagents` — parallel or isolated multi-agent work with disjoint write ownership. Read [references/subagents.md](references/subagents.md).
4. **Ground repository targets (token-efficient):** For repo tasks where paths or commands are unconfirmed (especially `goal` and `subagents`), adopt user-supplied paths directly and verify unconfirmed targets with lightweight listings, grep, or narrow line-range reads. Never invent file paths, scripts, or validation commands.
5. **Draft the prompt:** Apply the mode contract below, state each rule once, and keep safety gates focused on true invariants.

## Repository Edit Rules

When the prompt authorizes code or file edits:

- Constrain **writes** to the relevant scope without banning **reads** needed to check callers, types, imports, or tests.
- Require approval before irreversible, external, or scope-expanding actions: destructive operations, credentials, production data, remote writes, deployments, git commits/pushes, or unrelated package/schema changes.
- Require updating pertinent documentation **only when** the change alters public behavior, APIs, configuration, contracts, workflows, or operations. Do not add unconditional documentation chores to internal fixes.
- For edits, rewrites, or summaries, state what must be preserved before describing improvements.

## Mode Contracts

### `simple`

One crisp directive stating the outcome, essential inputs/constraints, and verification check. Collapse to 1–3 sentences whenever a template adds overhead.

### `advanced`

Structured brief using only the sections that change behavior:

- `Goal` — observable end state (for bugs: observed vs. expected behavior).
- `Context` — exact files, evidence, traces, or authoritative docs (omit if self-contained).
- `Scope & Constraints` — what to change, invariants to preserve, and approval gates. Allow reasonable, reversible assumptions within scope; if an approach hits an obstacle, adapt within scope rather than stopping prematurely.
- `Verification` — exact runnable checks or observable completion proof (and fallback evidence if a check cannot run).

### `goal`

Read [references/goal.md](references/goal.md) before drafting.

### `subagents`

Read [references/subagents.md](references/subagents.md) before drafting.

## Required Output

Once material questions are resolved, return:

1. **Selected Mode** — mode name plus one concise sentence explaining the choice.
2. **Enhanced Prompt** — copy-ready, enclosed in a fenced code block, with zero unresolved placeholders.
3. **Assumptions** — include only when a material assumption was needed.

Keep model or reasoning-effort recommendations out of the output unless the user asks for them; when requested, place them outside the prompt code block and match the lowest capability/effort tier that reliably meets the bar. Never execute the task described by the prompt.

## Quality Check

Before delivering, confirm that the prompt:

- commands direct execution with zero meta-prompt framing;
- states an observable outcome, clear write boundaries, and verifiable completion evidence;
- contains no unresolved placeholders, unsupported facts, duplicate rules, or legacy bloat;
- is written entirely in Technical English (preserving any requested output language as an instruction); and
- for `goal` or `subagents`, matches the loaded reference and uses verified repository paths and commands.
