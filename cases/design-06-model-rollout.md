# A smaller model is cheaper but misses a critical case

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

Quantization reduces measured memory on a candidate runtime, while a safety-critical slice regresses.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Separate numeric reconstruction error, task quality, hardware speed and business cost. Quantization is not acceptable solely because weights fit in memory. Define the slice requirement, compare paired cases and retain the previous artifact.

## Evidence to request

Runtime/configuration provenance, actual device measurements, slice-level evaluation, staged rollout, monitoring and rollback triggers.

## Failure modes to avoid

Calling Python-list quantization a hardware benchmark; choosing a quality threshold after seeing results; assuming code rollback reverses data/schema changes.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
