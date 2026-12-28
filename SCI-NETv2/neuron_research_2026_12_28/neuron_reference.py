"""Standard-library scalar neuron reference, not a biological simulation."""
from decimal import Decimal
from math import exp, isclose
import json

WEIGHTS = tuple(map(Decimal, ("0.85", "-0.60", "0.70", "0.45", "-0.50")))
BIAS = Decimal("0.20")
CASES = {
    "NEURON-COMP-2026-12-28-REFERENCE": ("0.98", "-0.51", "0.74", "1.01", "-0.84"),
    "NEURON-COMP-2026-12-28-MODIFIED": ("0.98", "-0.55", "0.74", "1.01", "-0.84"),
}

def evaluate(inputs):
    values = tuple(map(Decimal, inputs))
    if len(values) != len(WEIGHTS) or any(not v.is_finite() for v in values):
        raise ValueError("Five finite inputs required")
    products = tuple(v * w for v, w in zip(values, WEIGHTS))
    z = sum(products, BIAS)
    f = float(z)
    if f >= 0:
        y = 1.0 / (1.0 + exp(-f))
    else:
        e = exp(f)
        y = e / (1.0 + e)
    return {"inputs": list(map(str, values)), "weights": list(map(str, WEIGHTS)),
            "products": list(map(str, products)), "bias": str(BIAS),
            "z": str(z), "activation": y, "derivative": y * (1-y),
            "evidence": "analytical_reference", "firing_rate_established": False}

def regression():
    records = {key: evaluate(values) for key, values in CASES.items()}
    a, b = records.values()
    expected_products = tuple(map(Decimal, ("0.833", "0.306", "0.518", "0.4545", "0.420")))
    checks = [
        tuple(map(Decimal, a["products"])) == expected_products,
        Decimal(a["z"]) == Decimal("2.7315"),
        Decimal(b["z"]) == Decimal("2.7555"),
        isclose(a["activation"], 0.9388599967368074, rel_tol=0, abs_tol=1e-12),
        isclose(b["activation"], 0.9402232186555204, rel_tol=0, abs_tol=1e-12),
        isclose(a["derivative"], 0.05740190326416938, rel_tol=0, abs_tol=1e-12),
        isclose(b["derivative"], 0.05620351775657389, rel_tol=0, abs_tol=1e-12),
    ]
    if not all(checks):
        raise AssertionError("Scalar neuron regression failed")
    return {"checks_passed": sum(checks), "checks_total": len(checks), "experiments": records}

if __name__ == "__main__":
    print(json.dumps(regression(), indent=2, allow_nan=False))
