# The notebook works; the API does not

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

Validation is strong in a notebook, but the deployed service produces different predictions for the same row.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Compare exact feature ordering, preprocessing parameters, model revision, dtype and missing-value handling. Reproduce one synthetic request through both paths before retraining. The training artifact must contain the fitted preprocessing contract, not just model weights.

## Evidence to request

A versioned input/output fixture, serialized transform parameters, feature schema validation, deterministic parity test and a controlled rollback.

## Failure modes to avoid

Refitting the scaler on serving traffic; assuming the CSV column order is stable; logging real personal data to debug a shape mismatch.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
