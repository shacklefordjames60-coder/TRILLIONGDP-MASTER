"""Bounded exact total-positivity fixtures; no actual Xi or gate authority."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod, comb
from spectral_m0168 import exact_q
from determinants_m0184 import determinant
from JMS_GRH_17000000_MASTER_M0158 import Interval as I


def vandermonde_hankel(nodes, order, shift=0):
    if type(order) is not int or type(shift) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= order <= 8 or not 0 <= shift <= 1 or not 1 <= len(nodes) <= 16:
        raise ValueError('Reference budget exceeded')
    x = [exact_q(v) for v in nodes]
    m = [sum(t**(k+1) for t in x) for k in range(2*order+shift-1)]
    direct = determinant([[m[i+j+shift] for j in range(order)] for i in range(order)])
    expanded = sum((prod(t**(1+shift) for t in s)*prod((b-a)**2 for a,b in combinations(s,2))
                    for s in combinations(x,order)),Q(0))
    return direct, expanded


def minor_matrix(coefficients, rows, cols):
    if not 1 <= len(coefficients) <= 65 or not 1 <= len(rows) == len(cols) <= 8:
        raise ValueError('Reference budget exceeded')
    for indices in (rows,cols):
        if any(type(i) is not int for i in indices):
            raise TypeError('Exact integer indices required')
        if any(i<0 or i>64 for i in indices) or list(indices)!=sorted(set(indices)):
            raise ValueError('Require increasing distinct nonnegative indices')
    b = [v if type(v) is I else I.point(exact_q(v)) for v in coefficients]
    def entry(k):
        if k<0:
            return I.point(0)
        if k>=len(b):
            raise ValueError('Unknown coefficient; no implicit zero padding')
        return b[k]
    return [[entry(j-i) for j in cols] for i in rows]


def toeplitz_minor(coefficients, rows, cols):
    a = minor_matrix(coefficients,rows,cols)
    n = len(a)
    if all(v.lo==v.hi for row in a for v in row):
        return I.point(determinant([[v.lo for v in row] for row in a]))
    if n>6:
        raise ValueError('Interval determinant budget exceeded')
    total = I.point(0)
    for p in permutations(range(n)):
        sign = (-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        term = I.point(sign)
        for i,j in enumerate(p):
            term *= a[i][j]
        total += term
    return total


def finite_scan(coefficients, size, order):
    if type(size) is not int or type(order) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= order <= min(size,4) or not 1 <= size <= 8 or len(coefficients)<size:
        raise ValueError('Invalid or incomplete scan')
    checked = unresolved = 0
    for k in range(1,order+1):
        for rows in combinations(range(size),k):
            for cols in combinations(range(size),k):
                r = toeplitz_minor(coefficients,rows,cols)
                checked += 1
                if r.hi<0:
                    return dict(predicate='CONDITIONAL_NEGATIVE_MINOR', rows=rows, cols=cols,
                                interval=r, checked=checked, universal_grh_verified=False)
                unresolved += int(r.lo<0)
    return dict(predicate='UNRESOLVED' if unresolved else 'FINITE_MINORS_NONNEGATIVE',
                checked=checked, unresolved=unresolved, universal_grh_verified=False)


def schur_elementary(elementary, conjugate_partition):
    """Dual Jacobi-Trudi: det(e_(lambda'_i-i+j))."""
    lam = list(conjugate_partition)
    if not 1 <= len(lam) <= 8 or any(type(v) is not int for v in lam):
        raise ValueError('Invalid partition')
    if any(v<1 or v>32 for v in lam) or lam!=sorted(lam,reverse=True):
        raise ValueError('Invalid partition')
    e = [exact_q(v) for v in elementary]
    if not e or e[0]!=1:
        raise ValueError('Require e0=1')
    def at(k):
        if k<0: return Q(0)
        if k>=len(e): raise ValueError('Unknown elementary coefficient')
        return e[k]
    return determinant([[at(v-i+j) for j in range(len(lam))] for i,v in enumerate(lam)])
