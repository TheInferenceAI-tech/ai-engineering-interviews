# The queue keeps growing

[Interview course](../README.md) · [Calculation labs](../README.md#curriculum)

## Scenario

An inference endpoint receives a burst of long prompts. Mean latency looks acceptable but p99 and cancellations rise.

## Frame your answer

State the user-visible requirement, data boundary, scale, latency/quality constraint and what is unknown. Sketch the smallest system that lets you test your explanation. Give one alternative and the condition under which it would be preferable.

## Worked reasoning

Describe offered load, prompt/output distribution, prefill/decode resource use, queue age and cancellation propagation. A fixed request-count concurrency cap can hide token imbalance. Choose a bounded queue and admission/degradation policy before adding replicas.

## Evidence to request

Open-loop and closed-loop load definitions, latency histograms, token/queue budgets, cancellation resource-release checks and load-shedding acceptance criteria.

## Failure modes to avoid

Sizing at average traffic with no burst reserve; averaging percentiles across hosts; counting failed requests as zero-latency successes.

## Self-review rubric

Score each item 0 (missing), 1 (stated) or 2 (demonstrated with a calculation, test or concrete counterexample): problem framing, assumptions, data/access boundaries, technical reasoning, evaluation, and operation/recovery. The maximum is twelve, used only for self-review. It is not a validated hiring score or prediction of interview success.

Write your first answer before reading the worked reasoning. Have a peer challenge one assumption and explain how your recommendation changes. This is an original synthetic practice case, not a claim about a named employer's interview.
