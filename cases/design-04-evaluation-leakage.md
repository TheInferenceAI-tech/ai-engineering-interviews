# The best experiment keeps changing

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

A team repeatedly edits its prompt after inspecting the same test examples and reports the final test score.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

That set has become validation data. Recover a genuinely held-out evaluation protocol, freeze the candidate and rubric, and record every selection step. Use a training/validation/test boundary that also respects user/document/time groups.

## Evidence to request

A split manifest, experiment log, immutable candidate revision, item-level paired results and reviewer disagreement handling.

## Failure modes to avoid

Renaming the reused set to a test set; selecting only favorable examples; claiming a benchmark gain guarantees customer outcomes.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
