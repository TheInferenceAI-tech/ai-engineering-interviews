[![InferenceAI — AI Engineering Interviews](assets/banner.svg)](https://theinferenceai.tech)

# AI Engineering Interviews

[![Checks](https://github.com/TheInferenceAI-tech/ai-engineering-interviews/actions/workflows/check.yml/badge.svg)](https://github.com/TheInferenceAI-tech/ai-engineering-interviews/actions/workflows/check.yml) · **Python 3.11+** · **Standard library only** · [MIT](LICENSE)

Practice engineering judgment with four calculation labs and eight original design cases, worked reasoning, failure modes and evidence rubrics.

**[Start learning](#quick-start)** · **[Curriculum](#curriculum)** · **[How to practice](#how-to-practice)** · **[Contribute](CONTRIBUTING.md)**

## Who this is for

Python, basic probability and familiarity with an ML application. Cases are original practice scenarios, not company interview reports. This repository contains written lecture notes and small runnable experiments. It is an initial focused course, with 4 shipped exercises; it does not claim a complete degree, production service, recorded-video series or hiring outcome.

## Quick start

```bash
git clone https://github.com/TheInferenceAI-tech/ai-engineering-interviews.git
cd ai-engineering-interviews
python3 check.py --list
python3 check.py --solutions
python3 -m examples.demo
```

No dependency installation or account is required. `--solutions` should print 4 `PASS` lines. The demo prints results from the first worked example in each lesson. These checks use tiny synthetic fixtures, not a model download, database, network call or GPU.

## Curriculum

![Learning path: calculate, then design, then defend decisions](assets/learning-path.svg)


Each unit follows **understand → implement → test → explain**. Read in order or choose a unit whose prerequisites you can already demonstrate.

| Unit | Lecture and worked example | Exercise | Test contract |
|---|---|---|---|
| 01 | [Capacity starts with units and assumptions](lessons/01-capacity-plan.md) | [Implement](exercises/01_capacity_plan.py) | [Cases](cases/01_capacity_plan.json) |
| 02 | [Derive when a cache pays for itself](lessons/02-cache-break-even.md) | [Implement](exercises/02_cache_break_even.py) | [Cases](cases/02_cache_break_even.json) |
| 03 | [Detect a changed distribution without inventing a cause](lessons/03-total-variation.md) | [Implement](exercises/03_total_variation.py) | [Cases](cases/03_total_variation.json) |
| 04 | [Report regressions as well as an average gain](lessons/04-paired-delta.md) | [Implement](exercises/04_paired_delta.py) | [Cases](cases/04_paired_delta.json) |

## Explore these ideas on InferenceAI

These related pages extend the local material; the website exercises can have different inputs and test contracts.

- [Explore worked interview questions](https://theinferenceai.tech/interview-articles)
- [Build a portfolio project](https://theinferenceai.tech/projects)

## How to practice

1. Read the lecture and calculate its worked example before opening the reference.
2. Edit the corresponding file under `exercises/`. Fresh starters intentionally contain a TODO exception.
3. Run `python3 check.py --exercise 01` (replace `01` with the unit ID). A failing starter is expected; explain each failed case and implement the contract.
4. Add a counterexample or invariant, compare your approach with `reference.py`, and write down a limitation.

Use `python3 check.py --exercise 01 --file path/to/your_solution.py` for another local file. The checker imports and executes that file as normal Python; it is not a security sandbox. Public exercise tests are not hidden assessments or proof of general correctness.

## Verify the repository

```bash
python3 tools/check_repository.py
python3 -m unittest discover -s tests -v
python3 check.py --solutions
```

CI runs these contracts, mathematical/property checks, syntax checks and demos on Python 3.11 and 3.13. It uses hosted runners with read-only tokens. No credentials or paid provider are needed. See [maintenance and release policy](MAINTAINERS.md) and [changes](CHANGELOG.md).

## From a lab to a real system

These functions make assumptions visible. Before reuse, define numeric/input bounds, failure behavior, data and model versions, authorization, load, observability and deployment acceptance for your actual application. A passing small fixture is not a benchmark, independent technical review or production-readiness certificate.

## Continue learning

- [Choose your next track](https://github.com/TheInferenceAI-tech/ai-engineering-roadmap)
- [Learn on InferenceAI](https://theinferenceai.tech/interview-articles)
- [Explore all public learning repositories](https://github.com/TheInferenceAI-tech)

Original notes, reference code and synthetic fixtures are released under [MIT](LICENSE). Feedback and corrections are welcome through issues and pull requests. Current maintainer: [@harshalDharpure](https://github.com/harshalDharpure). Read [contributing](CONTRIBUTING.md), [community conduct](CODE_OF_CONDUCT.md) and [security reporting](SECURITY.md).

## Design casebook

Eight original scenarios complement the four calculation labs. Each includes worked reasoning, requested evidence, failure modes and a self-review rubric.

| Case | Scenario |
|---|---|
| 01 | [The answer is fluent but wrong](cases/design-01-retrieval-quality.md) |
| 02 | [The notebook works; the API does not](cases/design-02-training-serving-skew.md) |
| 03 | [The queue keeps growing](cases/design-03-overload.md) |
| 04 | [The best experiment keeps changing](cases/design-04-evaluation-leakage.md) |
| 05 | [The fast answer belongs to another customer](cases/design-05-tenant-cache.md) |
| 06 | [A smaller model is cheaper but misses a critical case](cases/design-06-model-rollout.md) |
| 07 | [A data refresh changes every metric](cases/design-07-dataset-lineage.md) |
| 08 | [An agent calls a write tool while reading a document](cases/design-08-tool-boundaries.md) |
