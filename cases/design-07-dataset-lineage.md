# A data refresh changes every metric

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

A nightly pipeline adds records and all reported scores improve. No model code changed.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Verify join cardinality, duplicate identities, label availability, split boundaries and whether evaluation rows leaked into training. Reconcile raw counts and totals by dataset revision. A changing denominator can explain a metric without a model improvement.

## Evidence to request

Immutable source snapshots, split IDs, duplicate/group audits, count reconciliation and a controlled rerun using the old model and new/old datasets.

## Failure modes to avoid

Dropping malformed rows without a report; using future labels; comparing metrics from different populations as if they were paired.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
