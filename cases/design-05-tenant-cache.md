# The fast answer belongs to another customer

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

A cache improves latency, but an answer includes a private document from another workspace.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Treat this as a data isolation incident. Restrict affected caching and preserve appropriate evidence without spreading private content. Re-establish authorization at retrieval and cache access. Include tenant, permissions and document/model revisions in the design.

## Evidence to request

Cross-tenant negative tests, deletion/invalidation behavior, incident ownership and a controlled re-enable gate. Use synthetic tenant data for tests.

## Failure modes to avoid

Treating privacy as a latency tradeoff; relying only on a user-controlled namespace string; copying leaked content into a public issue.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
