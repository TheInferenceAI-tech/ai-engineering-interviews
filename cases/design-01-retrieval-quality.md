# The answer is fluent but wrong

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

A support assistant retrieves five passages and produces a confident answer. Users report that the latest policy is missing.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Separate corpus freshness, retrieval recall, context selection and answer support. Preserve document revisions and query IDs. First inspect whether the correct policy was ingested and authorized, then whether it was retrieved and retained in context. Only inspect the generation instruction after identifying where the evidence was lost.

## Evidence to request

A small labeled set with answerable and unanswerable queries, source revision checks, retrieval recall at a fixed k, claim-support review and an abstention policy.

## Failure modes to avoid

Reporting citation-ID coverage as factual correctness; changing several components at once; using private customer text in a public regression fixture.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
