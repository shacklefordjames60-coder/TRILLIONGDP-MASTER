"""JMIE-01 v0.2 research extension. Project attribution: JShackleford.
Read-only mathematical diagnostics; no execution authority.
"""
from fractions import Fraction
from math import isqrt
from hashlib import sha256
from hmac import compare_digest


def rational(x):
    if type(x) not in (int, str, Fraction):
        raise TypeError('Expected exact rational input')
    return Fraction(x)


def toeplitz_covariance(samples, order):
    """Biased, centered autocovariance; zero-padded Gram construction."""
    x = tuple(map(rational, samples))
    n = len(x)
    if type(order) is not int or not 1 <= order <= min(n, 64) or n > 4096:
        raise ValueError('Invalid sample count/order')
    mean = sum(x) / n
    y = tuple(v - mean for v in x)
    c = tuple(sum(y[t] * y[t+k] for t in range(n-k)) / n
              for k in range(order))
    return tuple(tuple(c[abs(i-j)] for j in range(order))
                 for i in range(order))


def sqrt_enclosure(value, bits):
    """Exact dyadic bounds, not floating-point estimates."""
    q = rational(value)
    if q < 0 or type(bits) is not int or not 0 <= bits <= 4096:
        raise ValueError('Invalid radicand or precision')
    scale = 1 << bits
    k = isqrt((q.numerator * scale * scale) // q.denominator)
    lo = Fraction(k, scale)
    hi = lo if lo * lo == q else Fraction(k+1, scale)
    return lo, hi


def compare_sqrt(value, threshold, max_bits=256):
    """Strict-below vs at-or-above comparison; abstain at budget limit."""
    q, t = rational(value), rational(threshold)
    if t < 0 or q < 0 or type(max_bits) is not int or not 1 <= max_bits <= 4096:
        raise ValueError('Invalid comparison inputs')
    if q == t*t:
        return 'AT_OR_ABOVE', 0
    bits = min(8, max_bits)
    while True:
        lo, hi = sqrt_enclosure(q, bits)
        if hi < t:
            return 'BELOW', bits
        if lo >= t:
            return 'AT_OR_ABOVE', bits
        if bits == max_bits:
            return 'UNKNOWN', bits
        bits = min(bits*2, max_bits)


def converge(records, min_groups=2):
    """Records: (trusted_group_id, lower, upper).
    Caller must authenticate group membership, shared target and freshness.
    Intersection is valid only if every accepted bound covers that target.
    """
    if type(min_groups) is not int or min_groups < 2:
        raise ValueError('At least two independent groups required')
    rows = tuple((group, rational(lo), rational(hi)) for group, lo, hi in records)
    if any(type(g) is not str or not g.strip() or lo > hi for g,lo,hi in rows):
        raise ValueError('Invalid evidence record')
    if not rows:
        return 'INSUFFICIENT', None
    lo, hi = max(r[1] for r in rows), min(r[2] for r in rows)
    if lo > hi:
        return 'CONFLICT', None
    if len({r[0] for r in rows}) < min_groups:
        return 'INSUFFICIENT', None
    return 'CONSISTENT', (lo, hi)


def _leaf(payload):
    if type(payload) is not bytes:
        raise TypeError('Expected canonical bytes')
    return sha256(b'\x00' + payload).digest()


def _node(left, right):
    return sha256(b'\x01' + left + right).digest()


def _root(count, top):
    return sha256(b'\x02' + count.to_bytes(8, 'big') + top).digest()


def merkle_proof(payloads, index):
    """Ordered, count-bound tree; duplicate final node at odd widths."""
    level = list(map(_leaf, payloads))
    count = len(level)
    if type(index) is not int or not 0 <= index < count:
        raise ValueError('Invalid leaf index')
    path = []
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        path.append(level[index ^ 1])
        level = [_node(level[i], level[i+1]) for i in range(0,len(level),2)]
        index //= 2
    return _root(count, level[0]), tuple(path)


def verify_merkle(payload, index, count, proof, trusted_root):
    if (type(count) is not int or not 1 <= count < 2**64 or
        type(index) is not int or not 0 <= index < count or
        type(trusted_root) is not bytes or len(trusted_root) != 32):
        return False
    current = _leaf(payload)
    width = count
    for sibling in proof:
        if width <= 1 or type(sibling) is not bytes or len(sibling) != 32:
            return False
        if width % 2 and index == width-1 and sibling != current:
            return False
        current = _node(sibling,current) if index % 2 else _node(current,sibling)
        index //= 2
        width = (width+1)//2
    return width == 1 and compare_digest(_root(count,current),trusted_root)
