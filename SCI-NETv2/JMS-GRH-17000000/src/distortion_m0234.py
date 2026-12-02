"""Exact restricted Gram ratios and squared gain checks; no theta-lift proof."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from spectral_m0168 import exact_q
from gram_bridge_m0227 import determinant


def matrix(rows):
    a = tuple(tuple(map(exact_q, row)) for row in rows)
    if not 1 <= len(a) <= 6 or not 1 <= len(a[0]) <= 6:
        raise ValueError('Matrix budget exceeded')
    if any(len(row) != len(a[0]) for row in a):
        raise ValueError('Ragged matrix')
    if any(abs(x.numerator)>10**9 or x.denominator>10**9 for row in a for x in row):
        raise ValueError('Coordinate budget exceeded')
    return a


def gram(a):
    return tuple(tuple(sum((row[i]*row[j] for row in a), Q(0))
                       for j in range(len(a[0]))) for i in range(len(a[0])))


def psd(a):
    """All principal minors test for an exact real symmetric matrix."""
    n = len(a)
    return all(determinant([[a[i][j] for j in ix] for i in ix]) >= 0
               for k in range(1, n+1) for ix in combinations(range(n), k))


def chain_distortion(basis, operators, squared_bounds):
    """Verify supplied restricted squared gains using exact Gram inequalities."""
    b = matrix(basis)
    ops, bounds = tuple(operators), tuple(squared_bounds)
    k = len(b[0])
    if not 1 <= k <= min(4,len(b)) or not 1 <= len(ops) <= 8 or len(ops)!=len(bounds):
        raise ValueError('Invalid rank or stage budget')
    g = gram(b); initial = previous = determinant(g)
    if initial <= 0:
        raise ValueError('Independent initial basis required')
    ratios, lows, highs = [], [], []
    for op, pair in zip(ops,bounds):
        t = matrix(op)
        l,u = map(exact_q,pair)
        if len(t[0]) != len(b) or not 0 < l <= u:
            raise ValueError('Invalid dimensions or squared gain bounds')
        b = tuple(tuple(sum((x*b[j][i] for j,x in enumerate(row)),Q(0))
                        for i in range(k)) for row in t)
        h = gram(b); current = determinant(h)
        if current <= 0:
            raise ValueError('Transported subspace lost rank')
        if not psd([[h[i][j]-l*g[i][j] for j in range(k)] for i in range(k)]) or not psd([[u*g[i][j]-h[i][j] for j in range(k)] for i in range(k)]):
            raise ValueError('Restricted gain premise rejected')
        ratios.append(current/previous); lows.append(l**k); highs.append(u**k)
        previous,g = current,h
    ratio = previous/initial
    lo,hi = prod(lows),prod(highs)
    if prod(ratios)!=ratio or not lo<=ratio<=hi:
        raise ArithmeticError('Volume ratio consistency failure')
    return dict(rank=k,stage_ratios=tuple(ratios),ratio=ratio,lower=lo,upper=hi,
                theta_bound_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
