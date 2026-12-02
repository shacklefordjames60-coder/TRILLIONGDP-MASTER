"""Exact rational symmetric definite pencil certificates, reference only."""
from fractions import Fraction as Q
from inertia_m0236 import symmetric, _counts
from gram_bridge_m0227 import determinant
from spectral_m0168 import exact_q


def _prepare(a, b):
    a, b = symmetric(a), symmetric(b)
    n = len(a)
    if len(b) != n or _counts(b, Q(0)) != (0, 0, n):
        raise ValueError('Require equal dimensions and positive definite metric')
    return a, b


def _shift(a, b, t):
    return _counts([[x-t*y for x,y in zip(ar,br)] for ar,br in zip(a,b)], Q(0))


def pencil_inertia(a, b, shift=0):
    a, b = _prepare(a,b)
    return _shift(a,b,exact_q(shift))


def enclose_pencil(a, b, steps=32):
    a, b = _prepare(a,b)
    n = len(a)
    if type(steps) is not int or not 0 <= steps <= 128:
        raise ValueError('Invalid bisection budget')
    db = determinant(b)
    trace = sum(b[i][i] for i in range(n))
    metric_floor = db / trace**(n-1)
    radius = max(sum(abs(x) for x in row) for row in a) / metric_floor
    intervals = []
    for k in range(1,n+1):
        lo,hi = -radius,radius
        for _ in range(steps):
            if lo == hi: break
            mid = (lo+hi)/2
            neg,zero,_ = _shift(a,b,mid)
            if k <= neg: hi = mid
            elif k <= neg+zero: lo = hi = mid; break
            else: lo = mid
        intervals.append((lo,hi))
    dl=du=Q(1)
    for lo,hi in intervals:
        corners=(dl*lo,dl*hi,du*lo,du*hi)
        dl,du=min(corners),max(corners)
    ratio=determinant(a)/db
    if not dl<=ratio<=du:
        raise ArithmeticError('Determinant product enclosure mismatch')
    g,u=intervals[0][0],intervals[-1][1]
    return dict(intervals=tuple(intervals),metric_floor=metric_floor,
                initial_radius=radius,determinant_ratio=ratio,
                determinant_enclosure=(dl,du),
                positive_definite=_counts(a,Q(0))==(0,0,n),
                weighted_condition_upper=u/g if g>0 else None,
                theta_bound_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
