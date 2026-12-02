"""Exact rational symmetric inertia and eigenvalue enclosures; reference only."""
from fractions import Fraction as Q
from distortion_m0234 import matrix
from spectral_m0168 import exact_q


def symmetric(rows):
    a = matrix(rows)
    n = len(a)
    if any(len(row) != n for row in a) or any(a[i][j] != a[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Square symmetric matrix required')
    return a


def _counts(a, shift):
    a = [[x - (shift if i == j else 0) for j,x in enumerate(row)] for i,row in enumerate(a)]
    neg = zero = pos = 0
    while a:
        n = len(a)
        pivot = next((i for i in range(n) if a[i][i]), None)
        if pivot is not None:
            order = [pivot] + [i for i in range(n) if i != pivot]
            a = [[a[i][j] for j in order] for i in order]
            d = a[0][0]
            neg += int(d < 0); pos += int(d > 0)
            a = [[a[i][j]-a[i][0]*a[0][j]/d for j in range(1,n)] for i in range(1,n)]
        else:
            pair = next(((i,j) for i in range(n) for j in range(i+1,n) if a[i][j]), None)
            if pair is None:
                zero += n
                break
            i,j = pair
            order = [i,j] + [r for r in range(n) if r not in pair]
            a = [[a[i][j] for j in order] for i in order]
            d = a[0][1]
            neg += 1; pos += 1
            a = [[a[i][j]-(a[i][0]*a[1][j]+a[i][1]*a[0][j])/d for j in range(2,n)] for i in range(2,n)]
    return neg, zero, pos


def inertia(rows, shift=0):
    """Return (strictly below, equal, strictly above) the rational shift."""
    return _counts(symmetric(rows), exact_q(shift))


def enclose(rows, steps=32):
    """Enclose each ordered eigenvalue by exact rational bisection."""
    a = symmetric(rows)
    if type(steps) is not int or not 0 <= steps <= 128:
        raise ValueError('Invalid bisection budget')
    n = len(a)
    radii = [sum((abs(a[i][j]) for j in range(n) if i != j), Q(0)) for i in range(n)]
    lower = min(a[i][i]-radii[i] for i in range(n))
    upper = max(a[i][i]+radii[i] for i in range(n))
    intervals = []
    for k in range(1,n+1):
        lo,hi = lower,upper
        for _ in range(steps):
            if lo == hi: break
            mid = (lo+hi)/2
            neg,zero,_ = _counts(a,mid)
            if k <= neg: hi = mid
            elif k <= neg+zero: lo = hi = mid; break
            else: lo = mid
        intervals.append((lo,hi))
    g = intervals[0][0]; u = intervals[-1][1]
    return dict(intervals=tuple(intervals), positive_definite=_counts(a,Q(0))==(0,0,n),
                condition_upper=u/g if g>0 else None,
                theta_bound_verified=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
