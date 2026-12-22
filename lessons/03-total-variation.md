# 03 · Detect a changed distribution without inventing a cause

[Previous](./02-cache-break-even.md) · [Course index](../README.md#curriculum) · [Next](./04-paired-delta.md)

**Prerequisites:** Python, basic probability and familiarity with an ML application. Cases are original practice scenarios, not company interview reports.

**Outcome:** Implement `total_variation(first, second)` and explain its assumptions.

Monitoring a model starts with a question about change. Total variation distance for two discrete distributions on the same bins is `0.5 * sum(abs(p_i-q_i))`. It lies between zero for identical distributions and one for disjoint support. The bins and their order must have the same meaning on both sides.

Comparing `[0.5,0.5]` to `[0.2,0.8]` gives one half times `(0.3+0.3)`, or `0.3`. Comparing `[1,0]` and `[0,1]` gives one. These are distances between the supplied probability vectors, not significance tests about the populations that produced the counts.

This lab requires nonnegative vectors that sum to one within a small absolute tolerance. It rejects a count vector such as `[10,20]`; normalize counts deliberately and retain the sample size in a separate report. Equal normalized distributions from ten and ten million examples contain very different amounts of sampling evidence.

**Exercise.** Implement the distance, reject incompatible vector lengths and invalid probability mass, and verify symmetry. Explain why a changed input distribution does not by itself prove a decrease in model quality or establish the cause of the change.

**Interview follow-up.** A feature monitor crosses its threshold after a marketing launch. What reference window, segmentation, minimum sample size and label-delay policy would you inspect before paging an operator or retraining a model? Consider whether a logging/schema change could explain the observation.

**Evidence rubric.** Preserve bin definitions, raw counts, timestamps and model/data versions. Compare business and model outcomes when labels arrive. Use a validated statistical decision procedure when significance or uncertainty matters; do not turn a single distance threshold into a causal claim.

## Worked example

```python
from reference import total_variation

result = total_variation([0.2, 0.8], [0.2, 0.8])
print(result)
# Expected (numeric values may be represented as floats):
# 0
```

## Build and check

Edit [`exercises/03_total_variation.py`](../exercises/03_total_variation.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 03
python3 check.py --solutions
```

The [public cases](../cases/03_total_variation.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://en.wikipedia.org/wiki/Total_variation_distance_of_probability_measures)
- [Continue on InferenceAI](https://theinferenceai.tech/interview-articles)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
