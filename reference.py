"""Original InferenceAI educational reference; see lesson limits before reuse."""
from __future__ import annotations

import math


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Expected a finite number")
    if not math.isfinite(value):
        raise ValueError("Expected a finite number")
    return float(value)


def _integer(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"Expected an integer >= {minimum}")
    return value


def _numbers(values, nonempty=True):
    result = [_number(value) for value in values]
    if nonempty and not result:
        raise ValueError("Expected a nonempty sequence")
    return result

def capacity_plan(arrival_rate, service_seconds, target_utilization=0.7):
    rate, duration, utilization = _number(arrival_rate), _number(service_seconds), _number(target_utilization)
    if rate < 0 or duration <= 0 or not 0 < utilization < 1:
        raise ValueError("Need nonnegative arrivals, positive service time and utilization in (0,1)")
    offered_load = rate * duration
    return {"offered_load": offered_load, "replicas": math.ceil(offered_load / utilization)}


def cache_break_even(hit_seconds, miss_seconds, baseline_seconds):
    hit, miss, baseline = _number(hit_seconds), _number(miss_seconds), _number(baseline_seconds)
    if hit < 0 or miss <= hit or baseline < 0:
        raise ValueError("Need 0 <= hit < miss and a nonnegative baseline")
    if baseline < hit:
        return None
    if baseline >= miss:
        return 0.0
    return (miss - baseline) / (miss - hit)


def total_variation(first, second):
    p, q = _numbers(first), _numbers(second)
    if len(p) != len(q) or any(x < 0 for x in p + q):
        raise ValueError("Need equally sized nonnegative probability distributions")
    if not math.isclose(math.fsum(p),1,rel_tol=0,abs_tol=1e-9) or not math.isclose(math.fsum(q),1,rel_tol=0,abs_tol=1e-9):
        raise ValueError("Probabilities must sum to one")
    return .5 * math.fsum(abs(a-b) for a,b in zip(p,q))


def paired_delta(baseline, candidate):
    baseline, candidate = _numbers(baseline), _numbers(candidate)
    if len(baseline) != len(candidate):
        raise ValueError("Need paired observations on the same examples")
    differences = [new-old for old,new in zip(baseline,candidate)]
    return {"mean_delta": math.fsum(differences) / len(differences), "wins": sum(x>0 for x in differences), "ties": sum(x==0 for x in differences), "losses": sum(x<0 for x in differences)}
