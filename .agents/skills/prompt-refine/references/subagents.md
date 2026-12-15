# Subagents Mode Reference

Use `subagents` mode when a task splits cleanly into independent workstreams where parallelism, context isolation, or independent verification outweighs coordination overhead. Keep tightly coupled edits sequential or with the coordinator.

## Core Rules

- **Explicit permission to parallelize:** Authorize the coordinator to delegate independent slices using the host's native subagent or swarm mechanism, without hardcoding proprietary tool names or rigid worker-count boilerplate.
- **Disjoint write ownership:** Partition file and directory write ownership so concurrent workers never edit the same file or shared state. Workers may read shared contracts, types, tests, or `AGENTS.md` as needed.
- **Model and effort neutrality:** Do not lock every worker to a flagship model or maximum reasoning effort. Inherit the active configuration by default, or differentiate capability tiers only when requested or clearly justified (for example, deeper reasoning for planning/review and faster balanced execution for bounded parallel workers, using the lowest reasoning effort that meets the quality bar). Honor explicit user model preferences.
- **Dependency-aware phasing:** Use a foundation phase only when shared types, schemas, or interfaces must exist before parallel dispatch; otherwise start parallel work directly.
- **Bounded worker briefs:** Every workstream specifies only what changes execution: role/slice, concrete outcome, write ownership, authoritative inputs, local validation command, and escalation boundary (no commits, pushes, destructive actions, or out-of-scope writes).
- **Coordinator integration gate:** The coordinator owns final review, cross-cutting seams, repository-wide validation, conditional documentation updates (only when behavior, contracts, config, or operations change), and final reporting. Treat worker reports as evidence to verify, not automatic proof of completion.

## Template

Adapt the number of phases and workstreams to the real dependency graph; omit Phase 1 if no shared foundation is required.

```markdown
# Coordinator Brief: [Observable Objective]

## Goal & Grounding
- Outcome: [Desired end state in the codebase/system]
- Source of truth: [Exact spec, issue, or authoritative file paths]
- Coordination: Delegate independent workstreams in parallel using native subagents. Keep write ownership strictly disjoint across concurrent workers; workers may read shared code and `AGENTS.md` as needed. [Optional: user-specified model/tier pairing, otherwise inherit active configuration.]

## Phase 1: Shared Foundation (Coordinator — omit if not needed)
- Targets: [Shared types, schemas, or interfaces required before fan-out]
- Actions: [Minimal baseline changes]
- Validation: Run `[exact native check]` before dispatching workers.

## Phase 2: Parallel Workstreams

### Workstream [N]: [Domain / Component]
- Outcome: [Bounded deliverable]
- Write ownership: [Exact confirmed paths to modify or add; do not edit files owned by other workstreams]
- Inputs: [Relevant contracts, specs, or `AGENTS.md` paths]
- Local validation: Run `[exact scoped test/lint/typecheck command]`
- Boundaries: Do not commit, push, mutate external state, or expand scope; escalate genuine blockers to the coordinator immediately.

(Repeat one concise block per independent workstream; optionally add an independent verifier workstream for diffs and tests.)

## Phase 3: Coordinator Integration & Verification Gate
- Review worker diffs against contracts and reconcile cross-cutting seams.
- Run `[exact repository-wide validation command]`.
- Update pertinent documentation only if public behavior, configuration, contracts, or operations change.
- Ask before commits, pushes, deployments, remote writes, or destructive actions.
- Report verified outcomes, validation output, and any residual risks or blockers.
```
