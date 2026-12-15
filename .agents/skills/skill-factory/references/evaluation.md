# Evaluation Guide

Default to light iteration. Add independent forward-testing for complex or risky skills, and reserve deep eval suites for high-volume, objectively verifiable skills.

## Light iteration (default)

1. Write 2–3 realistic prompts a user would actually type.
2. Run the skill on each and inspect the real artifacts/outputs.
3. Note what succeeded and what failed.
4. Apply the smallest targeted fix to `SKILL.md` or resources; avoid turning a one-off example into a blanket rule.
5. Repeat until quality meets the bar.

## Independent forward-testing (complex or risky skills)

When a skill has multi-step branching, side effects, or subtle failure modes—and subagent delegation is available—validate it with a fresh agent pass:

1. Give the evaluating agent only the skill path, a realistic user request, and the minimum raw inputs. Do **not** leak the expected answer, suspected bug, or proposed fix.
2. Run in an isolated temporary workspace so generated artifacts do not pollute the working tree.
3. Ask approval first if testing requires elevated permissions, external/live systems, or material cost.
4. Check observable outcomes and real invariants—avoid fragile tests that only match exact headings, wording, or regexes.
5. Make only changes supported by observed behavior.

## Deep evals (high-volume skills)

Use only when the skill runs repeatedly with objective pass/fail criteria:

- Compare with-skill vs. without-skill (or old vs. new version) on the same representative prompt slice.
- Grade with objective assertions (pass/fail + evidence) and track quality, latency, and token deltas.
- Test trigger accuracy separately with near-miss negative prompts (verify both `name` clarity and `description` negative triggers).
