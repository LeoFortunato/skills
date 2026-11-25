# Security Guide

A skill is security-sensitive when it generates config or code controlling access to data, auth, secrets, network exposure or elevated privileges.

## How to surface risk

1. Add a `## Security` section in `SKILL.md` itself, not only in references.
2. Warn at the point of risk:
   ```markdown
   > **Security: data leakage risk.** Cached data is PUBLIC by default.
   > User-specific fields MUST use `scope: PRIVATE`.
   ```
3. Use MUST/NEVER for hard requirements. Avoid soft language for security.
4. Ask the user about their data model before generating sensitive config. Never guess what is private.
5. Add checklist items for every sensitive feature.

## Anti-patterns

- Describing a risky default without labeling it as security.
- Burying warnings only in references the agent may not load.
- Assuming the agent knows which fields are private.
