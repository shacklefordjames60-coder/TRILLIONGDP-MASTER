"""Exact rational models and conditional arithmetic determinant comparison."""
from fractions import Fraction as Q
from math import lcm, prod
from spectral_m0168 import exact_q


def determinant(rows):
    a = [list(map(exact_q, row)) for row in rows]
    n = len(a)
    if not 1 <= n <= 32 or any(len(row) != n for row in a):
        raise ValueError('Invalid square matrix or reference budget')
    d = Q(1)
    for j in range(n):
        k = next((i for i in range(j, n) if a[i][j]), None)
        if k is None:
            return Q(0)
        if k != j:
            a[j], a[k] = a[k], a[j]
            d = -d
        p = a[j][j]
        d *= p
        for i in range(j+1, n):
            r = a[i][j]/p
            for k in range(j+1, n):
                a[i][k] -= r*a[j][k]
            a[i][j] = Q(0)
    return d


def gram_bounds(rows):
    """Columns are vectors. Integer-denominator bound only for full rank."""
    a = tuple(tuple(map(exact_q, row)) for row in rows)
    if not 1 <= len(a) <= 64 or not 1 <= len(a[0]) <= min(32,len(a)):
        raise ValueError('Invalid matrix or reference budget')
    n = len(a[0])
    if any(len(row) != n for row in a):
        raise ValueError('Ragged matrix')
    g = [[sum((row[i]*row[j] for row in a),Q(0)) for j in range(n)] for i in range(n)]
    d = lcm(*(x.denominator for row in a for x in row))
    value = determinant(g)
    upper = prod(g[i][i] for i in range(n))
    lower = Q(1,d**(2*n)) if value > 0 else Q(0)
    if not lower <= value <= upper:
        raise ArithmeticError('Gram bounds failed')
    return dict(determinant=value,lower=lower,upper=upper,denominator=d,
                full_rank=value>0,project_certified=False,authorization='DISABLED')


def cancellation_bound(D,n,m,h,E,delta):
    """Conditional on external upper/lower determinant inequalities A-C."""
    if any(type(k) is not int for k in (D,n,m)):
        raise TypeError('Exact integer counts required')
    h,E,delta = map(exact_q,(h,E,delta))
    if not 1 <= n <= D or m < 1 or min(h,E,delta) < 0:
        raise ValueError('Invalid cancellation premises')
    exact = ((n-D)*h+(3*D+n)*E+2*delta)/ (n*m)
    relaxed = ((3*D+n)*E+2*delta)/(n*m)
    return dict(remainder_upper=exact,relaxed_upper=relaxed,
                premises_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
