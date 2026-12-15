# openai.yaml fields (full example + descriptions)

`agents/openai.yaml` is an optional OpenAI UI and invocation-policy adapter intended for the harness, not the agent. The skill's instructions and resources must remain usable by other agents without this file.

> **Overwrite warning:** `scripts/generate_openai_yaml.py` replaces the entire file. If an existing `agents/openai.yaml` already contains `policy` or `dependencies`, update only the intended fields in place instead of regenerating it.

## Full example

```yaml
interface:
  display_name: "Optional user-facing name"
  short_description: "Optional user-facing description"
  icon_small: "./assets/small-400px.png"
  icon_large: "./assets/large-logo.svg"
  brand_color: "#3B82F6"
  default_prompt: "Use $skill-name to draft a concise weekly status update."

dependencies:
  tools:
    - type: "mcp"
      value: "github"
      description: "GitHub MCP server"
      transport: "streamable_http"
      url: "https://api.githubcopilot.com/mcp/"

policy:
  allow_implicit_invocation: true
```

## Field descriptions and constraints

Top-level constraints:

- Quote all string values; keep keys and booleans unquoted.
- Keep `interface.default_prompt` short (typically 1 sentence) and explicitly reference the skill as `$skill-name`.
- Keep `policy.allow_implicit_invocation` at its default (`true`) unless the user explicitly asks for an explicit-only skill. Do not disable implicit invocation merely because a skill handles sensitive operations—keep it discoverable and require approval before mutating actions.

Field reference:

- `interface.display_name`: Human-facing title shown in UI skill lists and chips.
- `interface.short_description`: Short UI blurb (25–64 chars) shown in pickers when present.
- `interface.icon_small` / `interface.icon_large`: Paths to icon assets relative to the skill dir (typically `./assets/...`).
- `interface.brand_color`: Hex color used for UI accents.
- `interface.default_prompt`: Example starter prompt inserted when invoking the skill.
- `dependencies.tools[]`: Required external tools (`type: "mcp"`, `value`, `description`, `transport`, `url`).
- `policy.allow_implicit_invocation`: Boolean (default `true`). When `false`, the skill is excluded from automatic selection and runs only when explicitly invoked via `$skill-name`.
