# 01 · Capacity starts with units and assumptions

[Course index](../README.md#curriculum) · [Next](./02-cache-break-even.md)

**Prerequisites:** Python, basic probability and familiarity with an ML application. Cases are original practice scenarios, not company interview reports.

**Outcome:** Implement `capacity_plan(arrival_rate, service_seconds, target_utilization=0.7)` and explain its assumptions.

An interviewer asks how many workers a service needs. Start with dimensions: arrivals per second multiplied by seconds of service per request gives offered load in worker-seconds per second. Under a simple one-request-at-a-time replica model, dividing that load by a target utilization gives a first capacity estimate.

At twenty requests per second and mean service time `0.1` seconds, offered load is two. At target utilization `0.5`, the estimate is `ceil(2/0.5) = 4` replicas. State the target rather than silently sizing for one hundred percent utilization, where variability leaves no queueing headroom.

The formula assumes homogeneous replicas, a stable service-time distribution and work that scales with replica count. It does not derive a latency SLO, model burstiness, include failure reserves or represent a GPU scheduler with continuous batching. A zero arrival rate returns zero calculated replicas; an actual service may still keep a warm minimum for availability.

**Exercise.** Implement the estimate and validate units/ranges. Use a strictly positive service time and utilization strictly between zero and one. Explain what happens when measured service time doubles under a heavier prompt mix. Distinguish an arithmetic capacity worksheet from a load-test result.

**Interview follow-up.** One replica fails during a burst. What queue length and wait-time signals determine whether the system should reject work, degrade a feature or add capacity? A strong answer identifies the latency budget, admission rule, recovery time and a measurable acceptance gate, not just another autoscaling adjective.

**Evidence rubric.** Show the calculation, name assumptions, propose a bounded load test and preserve a rollback path. Do not promise that four replicas meet p99 latency without measuring the arrival and service distributions under the intended load.

## Worked example

```python
from reference import capacity_plan

result = capacity_plan(20, 0.1, 0.5)
print(result)
# Expected (numeric values may be represented as floats):
# {'offered_load': 2, 'replicas': 4}
```

## Build and check

Edit [`exercises/01_capacity_plan.py`](../exercises/01_capacity_plan.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 01
python3 check.py --solutions
```

The [public cases](../cases/01_capacity_plan.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://queue.acm.org/detail.cfm?id=3022184)
- [Continue on InferenceAI](https://theinferenceai.tech/interview-articles)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
