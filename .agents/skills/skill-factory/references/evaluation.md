# Evaluation Guide (light mode)

Default to light iteration. Deep evals only pay off for high-stakes, repeatable skills.

## Light iteration (default)

1. Write 2-3 realistic prompts a real user would type.
2. Run the skill on each; save outputs.
3. Ask the user: what worked, what failed?
4. Fix `SKILL.md` or resources; generalize instead of overfitting to one example.
5. Repeat until feedback is empty or progress stalls.

Good for: subjective output (writing, design) or low-volume skills.

## Deep evals (optional)

Use only when the skill will run many times with verifiable output:

- Run each prompt with-skill and without-skill (or old-skill).
- Grade with objective assertions (pass/fail plus evidence).
- Compare deltas in quality, time and tokens.
- Optimize `description` separately for trigger accuracy with near-miss negatives.

Skip deep evals when there are no subagents, no browser, or the output is subjective.
