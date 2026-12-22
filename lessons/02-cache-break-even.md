# 02 · Derive when a cache pays for itself

[Previous](./01-capacity-plan.md) · [Course index](../README.md#curriculum) · [Next](./03-total-variation.md)

**Prerequisites:** Python, basic probability and familiarity with an ML application. Cases are original practice scenarios, not company interview reports.

**Outcome:** Implement `cache_break_even(hit_seconds, miss_seconds, baseline_seconds)` and explain its assumptions.

A cache can make misses slower because every miss first performs a lookup. Let `h` be hit fraction, `H` hit latency, `M` miss latency including lookup overhead, and `B` the baseline latency without caching. Expected cached latency is `h*H + (1-h)*M` under a simple mixture model.

To be no slower on average, solve `h*H + (1-h)*M <= B`. For `H < M`, the threshold is `(M-B)/(M-H)`. With hit latency one, miss latency five and baseline three, at least half the requests must hit. At a baseline below the hit latency, no hit rate can meet the target; this function returns `None`. When even a miss meets the baseline, the required hit fraction is zero.

**Exercise.** Implement all three regions rather than clipping every result blindly. Check the boundary where the baseline equals hit latency: one hundred percent hits are required to be no slower. Document that equality means matching average latency, not a strict improvement.

An average does not describe the tail. A cache can improve mean latency while expensive misses dominate p99. Its hit-rate distribution may also change after a deployment, model revision, document invalidation or tenant mix change. A cost model must separately include storage, lookup expense and consistency work.

**Interview follow-up.** A cache has a high measured hit rate but users report stale answers. What belongs in the cache key, what expires the entry, and how is tenant authorization enforced? A strong answer treats freshness and data isolation as correctness requirements rather than performance tradeoffs to hide.

**Evidence rubric.** Derive the threshold with units, evaluate hot and cold behavior, report hit and miss distributions, and include invalidation tests. Never use a latency calculation to justify exposing private answers across users.

## Worked example

```python
from reference import cache_break_even

result = cache_break_even(1, 5, 3)
print(result)
# Expected (numeric values may be represented as floats):
# 0.5
```

## Build and check

Edit [`exercises/02_cache_break_even.py`](../exercises/02_cache_break_even.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 02
python3 check.py --solutions
```

The [public cases](../cases/02_cache_break_even.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [Continue on InferenceAI](https://theinferenceai.tech/interview-articles)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
