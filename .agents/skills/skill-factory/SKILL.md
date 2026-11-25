---
name: skill-factory
description: "Create, edit, audit, validate, or package reusable agent skills, including SKILL.md metadata, descriptions, workflows, and supporting resources. Use for skill development or maintenance."
metadata:
  author: Leonardo Fortunato
  license: MIT
  source: "Derived from OpenAI and Anthropic skill-creator"
---

# Skill Factory

Create lean, reusable skills for any agent. A skill is an onboarding guide that turns a general agent into a specialist: workflows, domain knowledge and tooling it cannot be expected to know.

## Core principles

**Concise is key.** The context window is shared with system prompt, history and the task. Add only what the agent does not already know. Challenge each paragraph: does it justify its token cost? Prefer concise examples over verbose explanations.

**Degrees of freedom.** Match specificity to fragility:

- **High freedom (text guidance):** multiple approaches valid. Say WHAT and WHY, not step-by-step HOW.
- **Medium freedom (pseudocode plus params):** a preferred pattern exists but details vary.
- **Low freedom (scripts in `scripts/`):** fragile, exact or repetitive operations. Put code in executable scripts, not in prose.

Default: the agent is already smart. Document domain knowledge, decision logic and gotchas, not tool basics.

**Progressive disclosure.** Three load levels:

1. **Metadata** (`name` plus `description`) — always in context, ~100 words. This decides triggering.
2. **Body** (`SKILL.md`) — loaded on activation. Keep under 500 lines.
3. **Bundled resources** — loaded or executed on demand. Unlimited in size.

Keep variant-specific detail out of the body. See `references/workflows.md` and `references/output-patterns.md`.

## Anatomy

```
skill-name/
├── SKILL.md (required: frontmatter plus instructions)
├── scripts/ (optional: executable code, run not loaded)
├── references/ (optional: docs loaded on demand)
├── assets/ (optional: templates used in output, never loaded)
└── agents/ (optional: platform-specific UI metadata)
```

| Location | Use for |
|---|---|
| `SKILL.md` | Core workflow, decision trees, gotchas |
| `scripts/` | Deterministic or repeatedly rewritten code |
| `references/` | Schemas, API docs, long guides |
| `assets/` | Templates, images, boilerplate for output |

Do NOT create `README.md`, `INSTALLATION_GUIDE.md`, `QUICK_REFERENCE.md` or `CHANGELOG.md` inside a skill. `SKILL.md` is the readme.

## Naming and frontmatter

- `name`: lowercase letters, digits, hyphens only; under 64 chars; no leading/trailing `--`; must match directory name.
- `description`: what the skill does AND when to trigger. Put all "when to use" info here, never only in the body. Be specific and slightly pushy. Max 1024 chars, no angle brackets.
- Allowed frontmatter keys: `name`, `description`, `license`, `compatibility`, `allowed-tools`, `metadata`. Nothing else.

Good description: `Work with PDF forms: (1) filling fields, (2) extracting field info, (3) converting pages to images. Use when the user mentions PDF forms, fillable fields or page rendering.`
Bad description: `Helps with PDFs.`

Keep the core skill usable without platform-specific metadata. If OpenAI UI metadata is explicitly needed, generate `agents/openai.yaml` with `scripts/generate_openai_yaml.py`; see `references/openai_yaml.md`.

## Creation process

Follow in order; skip a step only with a clear reason.

### 1. Understand with concrete examples

Collect 2-3 real examples of use before writing. Ask: what should the skill enable? What phrases should trigger it? What output format? What are edge cases and dependencies? Extract answers from history first when the user says "turn this into a skill".

### 2. Plan reusable contents

For each example, decide what to bundle:

- Rewritten code each time -> `scripts/` (e.g. `rotate_pdf.py`).
- Re-discovered knowledge each time -> `references/` (e.g. `schema.md`).
- Copied boilerplate each time -> `assets/` (e.g. template dir).

Create only directories actually needed.

### 3. Initialize

```bash
scripts/init_skill.py <skill-name> --path <output-dir> [--resources scripts,references] [--examples] [--interface key=value]
```

Creates the dir, `SKILL.md` template with TODOs and optional resource dirs. The `--interface` option adds OpenAI UI metadata only when requested. Normalize names to hyphen-case. Delete unneeded placeholders afterwards.

### 4. Edit

Implement resources first, then `SKILL.md`. Write for another agent instance: imperative form, opinions over hedging, explain WHY not just MUST. Test every script by running it.

Structure the body by fit: workflow-based (sequential steps), task-based (operations), reference/guidelines (standards) or capabilities-based (features). Patterns can mix.

### 5. Validate and package

```bash
scripts/quick_validate.py <path/to/skill>
scripts/package_skill.py <path/to/skill> [./dist]
```

Packaging validates first (frontmatter, naming, structure) then zips to `.skill`. Fix errors and retry; do not ship invalid skills.

### 6. Iterate lightly

Use the skill on 2-3 real tasks. Note struggles, fix `SKILL.md` or resources, retest. Keep the prompt lean: remove what does not pull its weight, generalize from feedback instead of overfitting to one example. See `references/evaluation.md` for when deeper evals pay off.

## Security

If the skill generates config or code controlling access, secrets, auth, network exposure or elevated privileges, it is security-sensitive:

- Add a `## Security` section in `SKILL.md` (not only in references).
- Place blockquote warnings at the point of risk: `> **Security: ...**`.
- Use MUST/NEVER for hard requirements, not soft suggestions.
- Ask the user about their data model before generating security-sensitive config; never guess what is private.
- Add matching checklist items for every sensitive feature.

## Checklist before publishing

- [ ] `name` matches dir and follows naming rules
- [ ] `description` states what plus numbered trigger conditions
- [ ] `SKILL.md` under 500 lines; references focused and linked from body
- [ ] Instructions imperative, with concrete examples
- [ ] Scripts tested by execution; placeholders removed
- [ ] `## Security` present when applicable, with validation items
- [ ] Platform-specific metadata remains optional and consistent with the skill (when used)

## Ground rules

- ALWAYS put trigger conditions in `description`.
- ALWAYS link reference files from `SKILL.md` with when-to-read guidance.
- NEVER exceed 500 lines in `SKILL.md`; split to `references/`.
- NEVER duplicate content between body and references.
- PREFER specific examples over abstract explanations.
- PREFER opinionated happy path over listing options.

## References

- [Workflow patterns](references/workflows.md) — sequential vs conditional flows.
- [Output patterns](references/output-patterns.md) — templates and examples.
- [Security guide](references/security.md) — when and how to surface risks.
- [Evaluation guide](references/evaluation.md) — light iteration vs deep evals.
- [OpenAI UI metadata](references/openai_yaml.md) — optional adapter fields; the skill must work without them.
