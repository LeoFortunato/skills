# Goal Mode Reference

Use `goal` mode for one persistent, multi-turn autonomous objective (including explicit `/goal` requests) that runs across turns until verified complete without expanding authority.

## Core Rules

- **Single coherent objective:** Keep one observable outcome per prompt. Split unrelated backlog items into separate goals.
- **Evidence-based finish line:** Define concrete, runnable verification (tests, typecheck, build, rendered check, or measurable threshold) that lets the executor prove completion rather than assuming effort equals done.
- **Grounded paths and commands:** Confirm target files, sources of truth, and repository-native validation commands via lightweight discovery before drafting. Never guess paths or scripts.
- **Write boundaries, not read bans:** Name the expected write scope (`Modify` / `Add`) and non-goals, while allowing read-only inspection of callers, types, tests, or configs needed for correctness.
- **Conditional documentation updates:** Require updating pertinent documentation only when changes alter public behavior, APIs, contracts, configuration, workflows, or operations.
- **True safety gates:** Place commits, pushes, deployments, remote writes, credentials, production data, destructive operations, and material scope expansion behind explicit user approval.
- **Autonomous adaptation and partial blockers:** Give the executor room to make reversible assumptions and switch approaches within scope if the first path hits an obstacle. If a genuine blocker affects only part of the objective, finish unblocked work first, then stop and report what was attempted, the evidence, the blocker, and the decision needed. Avoid arbitrary retry counters.
- **Concise payload:** Keep the goal prompt tight; put lengthy specs or briefs in a referenced file and point to its path. Preserve an explicit host prefix (such as `/goal`) when requested.

## Template

Omit empty sections. Collapse to a compact paragraph for straightforward goals.

```markdown
[Optional host prefix, e.g. /goal] [Single observable outcome]. Done when [verifiable completion criteria].

Context:
- Source of truth: [Exact plan, spec, issue, or authoritative file path]
- Primary targets: [Exact confirmed source, test, or config paths]

Scope:
- Write scope: [Exact paths to modify or add]
- Preserve: [Public APIs, runtime behavior, data contracts, or invariants]
- Out of scope: [Explicit non-goals]
- Ask before: [Commits, pushes, deployments, remote writes, credentials, production data, destructive actions, or material scope expansion]

Execution:
- Treat current code, configuration, tests, and user instructions as truth over stale documentation.
- Make reasonable, reversible assumptions within scope; if an approach stalls, try an alternative approach within scope before escalating.
- Update pertinent documentation only if public behavior, configuration, contracts, or operations change.

Validation:
- Run `[exact repository-native validation command]`.
- Confirm [observable artifact, metric, or behavior].
- If a check cannot run, explain why and provide the next-best verifiable evidence.

Stop and ask only when:
- A missing user decision, credential, authorization, or conflicting requirement blocks progress.
- Completing the goal requires actions outside authorized scope.
- A genuine technical blocker remains after exhausting viable in-scope approaches (complete any unblocked parts first, then report attempted paths, evidence, and the input needed).
```
