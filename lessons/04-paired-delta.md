# 04 · Report regressions as well as an average gain

[Previous](./03-total-variation.md) · [Course index](../README.md#curriculum)

**Prerequisites:** Python, basic probability and familiarity with an ML application. Cases are original practice scenarios, not company interview reports.

**Outcome:** Implement `paired_delta(baseline, candidate)` and explain its assumptions.

An evaluation comparison should use the same examples for the baseline and candidate. Subtract the baseline score from the candidate score for each example, then summarize those paired differences. This lab assumes higher scores are better. For latency or error, reverse the comparison or transform the metric explicitly.

Suppose baseline scores are `[1,0,1]` and candidate scores are `[1,1,0]`. The average change is zero, but the result is not unchanged: one example improves, one regresses and one ties. A single aggregate can hide an important failure slice even when its arithmetic is correct.

Return the mean difference plus counts of wins, ties and losses. Reject empty or differently sized inputs. A tolerance is not silently applied to ties: this contract compares the supplied finite numbers exactly. An application using noisy measured metrics needs a separate meaningful-difference policy.

**Exercise.** Implement paired differences and check count conservation. Design an example where a positive average hides a regression on the most expensive failure type. Explain how you would preserve example identities so a shuffled result file cannot accidentally compare unrelated rows.

The mean difference is not a confidence interval, statistical significance result or deployment approval. Evaluation items may be correlated, selectively sampled or contaminated by training data. A small fixture is useful for testing the calculation, not for estimating real model quality.

**Interview follow-up.** A prompt revision improves a benchmark but fails on a customer case. Would you roll back, add a targeted guard, gather labels or change the evaluation set? State what evidence would change the decision and avoid tuning the held-out benchmark after every failure.

**Evidence rubric.** Include versioned paired examples, a stable scoring rubric, slice-level outcomes, failure review and a release gate. Keep human reviewer judgments distinct from an automated scorer and report uncertainty when making population claims.

## Worked example

```python
from reference import paired_delta

result = paired_delta([1, 0, 1], [1, 1, 0])
print(result)
# Expected (numeric values may be represented as floats):
# {'mean_delta': 0, 'wins': 1, 'ties': 1, 'losses': 1}
```

## Build and check

Edit [`exercises/04_paired_delta.py`](../exercises/04_paired_delta.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 04
python3 check.py --solutions
```

The [public cases](../cases/04_paired_delta.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm)
- [Continue on InferenceAI](https://theinferenceai.tech/interview-articles)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
