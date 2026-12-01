"""Exact bounded moment checks; no L-function correspondence or release authority."""
from fractions import Fraction as Q
from math import comb
from spectral_m0168 import exact_q


def psd_hankel(moments, dimension, shift=0):
    if type(dimension) is not int or type(shift) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= dimension <= 32 or shift < 0 or len(moments) < shift+2*dimension-1:
        raise ValueError('Invalid dimension or insufficient moments')
    a = [[exact_q(moments[i+j+shift]) for j in range(dimension)] for i in range(dimension)]
    for k in range(dimension):
        p = a[k][k]
        if p < 0 or (p == 0 and any(a[k][j] != 0 for j in range(k+1,dimension))):
            return False
        if p == 0:
            continue
        for i in range(k+1,dimension):
            for j in range(i,dimension):
                a[i][j] -= a[i][k]*a[k][j]/p
                a[j][i] = a[i][j]
    return True


def finite_stieltjes(moments, dimension):
    ordinary = psd_hankel(moments,dimension,0)
    shifted = psd_hankel(moments,dimension,1)
    return dict(ordinary=ordinary, shifted=shifted,
                predicate='FINITE_NECESSARY_CONDITIONS_PASS' if ordinary and shifted else 'STIELTJES_OBSTRUCTION',
                infinite_existence_verified=False, universal_grh_verified=False)


def finite_hausdorff(moments):
    if not 1 <= len(moments) <= 65:
        raise ValueError('Invalid or out-of-budget prefix')
    p = [exact_q(x) for x in moments]
    # Necessary finite differences, not a sufficient truncated moment test.
    return all(sum((-1)**j*comb(k,j)*p[n+j] for j in range(k+1)) >= 0
               for n in range(len(p)) for k in range(len(p)-n))


def atomic_uniqueness(moments, nodes, weights):
    """Match through degree 2d; uniqueness among positive real measures.

    The annihilator squared has degree 2d and zero integral. Any positive
    representing measure for the supplied prefix is supported on its roots;
    the first d moments uniquely determine the weights by Vandermonde.
    """
    d = len(nodes)
    if not 1 <= d <= 32 or len(weights) != d or not 2*d+1 <= len(moments) <= 65:
        raise ValueError('Invalid or out-of-budget atomic witness')
    x, w, p = ([exact_q(v) for v in seq] for seq in (nodes,weights,moments))
    if len(set(x)) != d or any(v <= 0 for v in w):
        raise ValueError('Distinct nodes and positive weights required')
    match = all(s == sum(v*t**k for t,v in zip(x,w)) for k,s in enumerate(p))
    return dict(predicate='EXACT_ATOMIC_PREFIX_UNIQUE' if match else 'MOMENT_MISMATCH',
                unique_positive_real_measure_for_prefix=match,
                nonnegative_support=match and all(t>=0 for t in x),
                universal_grh_verified=False, project_certified=False)
