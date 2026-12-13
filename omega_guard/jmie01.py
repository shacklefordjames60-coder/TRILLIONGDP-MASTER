"""JMIE-01: reference mathematical assurance for OMEGA-GUARD.

Project attribution: JShackleford. No dependency on RH/GRH being true.
Simulation only; no external connectors, credentials, or execution adapters.
"""
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from hashlib import sha256
from hmac import compare_digest
from math import isfinite, pi
from cmath import exp
import json

def exact(value):
    """Reject binary floats and booleans at the assurance boundary."""
    if type(value) not in (int, str, Fraction):
        raise TypeError("Use an integer, rational string or Fraction")
    return Fraction(value)

@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self):
        lo, hi = exact(self.lo), exact(self.hi)
        if lo > hi:
            raise ValueError("Reversed interval")
        object.__setattr__(self, "lo", lo)
        object.__setattr__(self, "hi", hi)

def weighted_risk(intervals, weights):
    """Exact convex interval enclosure; risk inputs must be in [0,1]."""
    intervals, weights = tuple(intervals), tuple(map(exact, weights))
    if not intervals or len(intervals) != len(weights):
        raise ValueError("Mismatched or empty inputs")
    if any(w < 0 for w in weights) or sum(weights) != 1:
        raise ValueError("Weights must be nonnegative and sum to one")
    if any(not isinstance(r, Interval) or r.lo < 0 or r.hi > 1
           for r in intervals):
        raise ValueError("Invalid normalized risk")
    return Interval(sum(w*r.lo for w,r in zip(weights,intervals)),
                    sum(w*r.hi for w,r in zip(weights,intervals)))

def residual_upper(observed, tail_bound):
    """Bound additive nonnegative residual risk only with a supplied bound.
    None means no defensible bound. Caller must substantiate the bound.
    """
    if not isinstance(observed, Interval) or observed.lo < 0:
        raise ValueError("Invalid observed interval")
    if tail_bound is None:
        return None
    tail = exact(tail_bound)
    if tail < 0:
        raise ValueError("Negative tail bound")
    return observed.hi + tail

def robust_pd(matrix):
    """Sufficient positive-definiteness test for symmetric interval matrices.
    Failure is inconclusive, not a proof of indefiniteness or source fraud.
    """
    n = len(matrix)
    if not n or any(len(row) != n for row in matrix):
        raise ValueError("Expected nonempty square matrix")
    if any(not isinstance(v, Interval) for row in matrix for v in row):
        raise TypeError("Expected interval entries")
    if any(matrix[i][j] != matrix[j][i] for i in range(n) for j in range(n)):
        raise ValueError("Expected symmetric interval matrix")
    return all(matrix[i][i].lo >
               sum(max(abs(matrix[i][j].lo), abs(matrix[i][j].hi))
                   for j in range(n) if j != i) for i in range(n))

def spectral_power(samples):
    """Mean-centered DFT diagnostic, approximate floating-point arithmetic.
    Equally spaced samples required; bounded size for reference implementation.
    Not an assurance proof or automated threat classifier.
    """
    samples = tuple(samples)
    n = len(samples)
    if not 2 <= n <= 512:
        raise ValueError("Expected 2 to 512 samples")
    if any(type(x) not in (int,float) or not isfinite(x) for x in samples):
        raise ValueError("Expected finite real samples")
    mean = sum(samples)/n
    power = tuple(abs(sum((x-mean)*exp(-2j*pi*k*t/n)
                         for t,x in enumerate(samples)))**2/n**2
                  for k in range(n//2+1))
    if not all(map(isfinite,power)):
        raise ValueError("Nonfinite spectral result")
    return power

GENESIS = "0"*64

def _validate_json(value):
    """Canonical subset: null, bool, int, str, list and string-keyed dict."""
    if value is None or type(value) in (bool,int,str):
        return
    if type(value) is list:
        for item in value:
            _validate_json(item)
        return
    if type(value) is dict and all(type(k) is str for k in value):
        for item in value.values():
            _validate_json(item)
        return
    raise TypeError("Unsupported canonical evidence type")

def evidence_digest(previous, record):
    """Versioned, domain-separated evidence hash, not source authentication."""
    if type(previous) is not str or len(previous)!=64 or any(
            c not in "0123456789abcdef" for c in previous):
        raise ValueError("Invalid previous digest")
    if type(record) is not dict:
        raise TypeError("Evidence must be a dictionary")
    _validate_json(record)
    payload = json.dumps(record, sort_keys=True, separators=(",",":"),
                         ensure_ascii=True, allow_nan=False).encode("ascii")
    return sha256(b"JMIE-01/evidence/v1\x00"+bytes.fromhex(previous)+payload).hexdigest()

def verify_chain(records, trusted_head):
    """Compare a reconstructed chain to an independently trusted head.
    Trust, signatures, freshness and source authenticity are external concerns.
    """
    if type(trusted_head) is not str or len(trusted_head)!=64:
        return False
    if any(c not in "0123456789abcdef" for c in trusted_head):
        return False
    head = GENESIS
    for record in records:
        head = evidence_digest(head, record)
    return compare_digest(head, trusted_head)

class Gate(Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"

GATES = tuple("G"+str(i) for i in range(8))

def disposition(gates, risk_upper, limit, *, human_authorized=False,
                source_verified=False, simulation=True):
    """Fail-closed eligibility only; never executes an action.
    Gate attestations must be supplied by an authenticated upstream verifier.
    """
    if simulation is not False:
        return "SIMULATION_ONLY"
    if source_verified is not True:
        return "HALTED_SOURCE_UNVERIFIED"
    if set(gates) != set(GATES) or any(gates[g] is not Gate.PASS for g in GATES):
        return "HELD_GATES"
    if risk_upper is None:
        return "HELD_UNBOUNDED_RISK"
    upper, threshold = exact(risk_upper), exact(limit)
    if upper < 0 or not 0 <= threshold <= 1:
        raise ValueError("Invalid risk/threshold")
    if upper >= threshold:
        return "BLOCKED_RISK"
    if human_authorized is not True:
        return "HELD_AUTHORIZATION"
    return "ELIGIBLE_NOT_EXECUTED"
