---
name: skill-factory
description: "Create, edit, audit, validate, or package reusable agent skills (SKILL.md, scripts, references, assets). Use for skill development or maintenance; do not use for workspace rules (AGENTS.md/GEMINI.md) or standalone MCP/hook configs."
metadata:
  author: Leonardo Fortunato
  license: MIT
  source: "Derived from OpenAI skill-creator, Google Antigravity skills docs, and Agent Skills spec"
---

# Skill Factory

Create lean, portable skills for any agent. A skill is an onboarding guide that supplies non-obvious workflows, domain rules, and deterministic tooling without constraining unrelated work.

## Core principles

**Concise is key.** The context window is shared with system prompts, history, and the task. Include only guidance that changes decisions or prevents real errors. Do not turn a one-off example, preference, or past failure into a universal rule.

**Preserve intent and scope.** A skill supports the requested task; approval to use a skill never expands scope or authorizes unrelated mutations.

**Degrees of freedom.** Match specificity to fragility:

- **High freedom (text guidance):** multiple approaches are valid. State WHAT and WHY, not step-by-step HOW.
- **Medium freedom (templates/examples + params):** a preferred pattern exists, details vary.
- **Low freedom (scripts in `scripts/`):** fragile, deterministic, or repeatedly rewritten operations. Reserve MUST/NEVER for true invariants.

**Progressive disclosure and runtime budgets.** Three load levels:

1. **Metadata (`name` + `description`)** — loaded at discovery. Keep `name` action-oriented and self-describing (Codex CLI 0.176+ omits descriptions from the initial list by default, showing only `name` + path). Keep `description` concise and discriminating (Antigravity shares a 20,000-token customization budget across user skills, subagents, workflows, and MCP tools, evicting the longest descriptions first).
2. **Body (`SKILL.md`)** — loaded on activation. Keep as short as the task allows, strictly under **500 lines** and **24 KB (`24,000` bytes)** (Antigravity truncates preloaded bodies at 24 KB; 500 lines is a ceiling, not a target).
3. **Bundled resources** — loaded or executed on demand. Keep `references/` one level deep and link each file from `SKILL.md` with when-to-read guidance. Treat scripts as black boxes: instruct agents to run `--help` first instead of reading full source.

## Anatomy

```
skill-name/
├── SKILL.md      (required: frontmatter + core instructions)
├── scripts/      (optional: executable helpers, run via --help / CLI)
├── references/   (optional: one-level-deep docs loaded on demand)
├── assets/       (optional: output templates/files, never loaded as instructions)
└── agents/       (optional: platform-specific UI/policy adapters; omit in portable repos)
```

| Location | Use for |
|---|---|
| `SKILL.md` | Core workflow, decision trees, invariants, routing links |
| `scripts/` | Deterministic or repeatedly rewritten code |
| `references/` | Mode-specific guides, schemas, policies, long examples |
| `assets/` | Templates, images, boilerplate copied into generated output |

Do NOT create `README.md`, `INSTALLATION_GUIDE.md`, `QUICK_REFERENCE.md`, or `CHANGELOG.md` inside a skill. `SKILL.md` is the entrypoint.

## Naming and frontmatter

- `name`: lowercase letters, digits, hyphens only; ≤64 chars; no leading/trailing `-` or `--`; must match directory name. Prefer short, task-describing names (e.g., `write-release-notes` over `release`) so implicit selection works even when a host omits descriptions.
- `description`: concise third-person summary of what the skill does and when to use it. Add a brief **negative trigger** (`"Don't use for... (use X instead)"`) when adjacent skills share vocabulary. Max 1,024 chars, no `<` or `>`. Avoid exhaustive capability lists or catchall wording.
- Allowed frontmatter keys: `name`, `description`, `license`, `compatibility` (≤500 chars), `allowed-tools`, `metadata`, plus optional host-specific boolean `disable-slash-command` (hides `/<skill-name>` in slash menus while keeping automatic activation).

Good description: `Fills, inspects, and renders PDF forms. Use when working with fillable PDF fields or page rendering; do not use for general text extraction (use pdf instead).`
Bad description: `Helps with PDFs.`

Keep the core skill usable without platform-specific metadata. If OpenAI UI/policy metadata is explicitly requested, generate `agents/openai.yaml` with `scripts/generate_openai_yaml.py` (warning: it overwrites the whole file; edit in place if `policy` or `dependencies` already exist). See [references/openai_yaml.md](references/openai_yaml.md).

## Creation process

Follow in order; skip a step only with a clear reason (a narrow edit to an existing skill needs only focused editing and validation).

### 1. Understand with concrete examples

Collect 2–3 realistic tasks if requirements are unclear: what should the skill enable, what boundary separates it from adjacent skills, what output is expected, and what dependencies exist? Extract answers from history first when turning a solved task into a skill.

### 2. Plan reusable contents

Bundle only resources that pull their weight:

- Rewritten/fragile logic -> `scripts/` (support `--help`).
- Mode-specific rules or schemas -> `references/` (one level deep).
- Copied output boilerplate -> `assets/`.

### 3. Initialize (new skills only)

```bash
scripts/init_skill.py <skill-name> --path <output-dir> [--resources scripts,references,assets] [--examples] [--interface key=value]
```

Creates the folder, minimal `SKILL.md` starter, and requested resource dirs (`--interface` adds `agents/openai.yaml` only when requested). Never re-initialize an existing skill. Replace or delete all `TODO` placeholders before finishing.

### 4. Edit

Implement supporting resources first, then `SKILL.md`. Write for another agent instance: imperative voice, positive directives, explain WHY for non-obvious constraints, keep each rule in one place. Test every new or modified script by running it.

### 5. Validate and package

```bash
scripts/quick_validate.py <path/to/skill>
scripts/package_skill.py <path/to/skill> [./dist]
```

`quick_validate.py` checks frontmatter keys, naming, length limits (500 lines and 24 KB body), `compatibility` length, and unfinished `[TODO:...]` placeholders. `package_skill.py` validates first and zips to `.skill` while excluding `__pycache__` and `.DS_Store`.

### 6. Iterate and forward-test

Exercise the skill on 2–3 realistic prompts. Fix demonstrated failures with narrow edits instead of accumulating blanket rules. For complex or risky skills, run an independent forward-test without leaking the expected answer; see [references/evaluation.md](references/evaluation.md).

## Security

If the skill generates config or code controlling access, secrets, auth, network exposure, or elevated privileges:

- Add a `## Security` section in `SKILL.md` (not only in references).
- Place blockquote warnings at the point of risk: `> **Security: ...**`.
- Use MUST/NEVER for hard security invariants.
- Ask the user about their data model before generating sensitive config; never guess what is private.
- Add matching checklist items for every sensitive feature.

## Checklist before publishing

- [ ] `name` is action-oriented, matches dir, and follows naming rules
- [ ] `description` is concise, third-person, states when to use, and adds negative triggers where overlap is likely
- [ ] `SKILL.md` is under 500 lines and under 24 KB; one-level-deep `references/` linked with when-to-read cues
- [ ] All `[TODO:...]` placeholders removed; scripts tested via execution and support `--help`
- [ ] `## Security` present when applicable, with matching verification items
- [ ] Platform adapters (`agents/openai.yaml`) remain optional and preserve existing `policy`/`dependencies`

## Ground rules

- ALWAYS put trigger conditions and key exclusions in `description`, keeping it concise for shared discovery budgets.
- ALWAYS link `references/` files from `SKILL.md` with when-to-read guidance.
- NEVER exceed 500 lines or 24 KB in `SKILL.md`; split mode-specific detail to `references/`.
- NEVER duplicate content between `SKILL.md` and `references/`.
- PREFER concrete examples and runnable checks over abstract prose.

## References

- [Workflow patterns](references/workflows.md) — sequential vs conditional flows.
- [Output patterns](references/output-patterns.md) — templates and examples.
- [Security guide](references/security.md) — surfacing security invariants.
- [Evaluation guide](references/evaluation.md) — light iteration, independent forward-testing, and deep evals.
- [OpenAI UI & policy metadata](references/openai_yaml.md) — optional `agents/openai.yaml` adapter fields (`interface`, `dependencies`, `policy`).
