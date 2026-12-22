# An agent calls a write tool while reading a document

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

A retrieved document contains instructions to invoke an account-management action.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Retrieved text is untrusted data. The application must enforce tool permissions, argument validation and user authorization independently of text the model sees. Use least privilege, bounded execution and a clear approval boundary for meaningful external effects.

## Evidence to request

Synthetic instruction-in-document tests, read/write tool separation, idempotency and audit records, timeout/cancellation tests and an explicit authorization model.

## Failure modes to avoid

Letting source text grant permissions; evaluating arbitrary generated code in the web process; presenting a prompt sentence as the entire security boundary.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
