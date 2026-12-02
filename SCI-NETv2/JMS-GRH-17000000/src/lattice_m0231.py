"""Exact integer congruence indices, not a theta-lift certificate."""
from itertools import combinations
from math import gcd, prod
from gram_bridge_m0227 import determinant


def _matrix(rows):
    a = tuple(tuple(row) for row in rows)
    if not 1 <= len(a) <= 5 or not 1 <= len(a[0]) <= 6:
        raise ValueError('Reference matrix budget exceeded')
    if any(len(row) != len(a[0]) for row in a):
        raise ValueError('Ragged matrix')
    if any(type(x) is not int or abs(x) > 10**9 for row in a for x in row):
        raise ValueError('Require bounded exact integers')
    return a


def _minor_gcd(a, k):
    g = 0
    for ii in combinations(range(len(a)), k):
        for jj in combinations(range(len(a[0])), k):
            g = gcd(g, int(determinant([[a[i][j] for j in jj] for i in ii])))
            if g == 1:
                return 1
    return g


def smith_invariants(rows):
    a = _matrix(rows)
    prev, factors = 1, []
    for k in range(1, min(len(a), len(a[0]))+1):
        d = _minor_gcd(a,k)
        if not d:
            break
        if d % prev:
            raise ArithmeticError('Determinantal divisor mismatch')
        factors.append(d//prev)
        prev = d
    if any(y%x for x,y in zip(factors,factors[1:])):
        raise ArithmeticError('Invariant factor mismatch')
    return tuple(factors)


def congruence_index(rows, moduli):
    """Index of all row congruences, allowing different positive moduli."""
    a = _matrix(rows)
    m = tuple(moduli)
    r = len(a)
    if len(m) != r or any(type(x) is not int or not 1 <= x <= 10**9 for x in m):
        raise ValueError('Invalid row moduli')
    b = tuple(row+tuple(m[i] if i==j else 0 for j in range(r)) for i,row in enumerate(a))
    g = _minor_gcd(b,r)
    size = prod(m)
    if not g or size % g:
        raise ArithmeticError('Augmented lattice index mismatch')
    index = size//g
    if len(set(m))==1:
        check = prod(m[0]//gcd(m[0],d) for d in smith_invariants(a))
        if check != index:
            raise ArithmeticError('Independent Smith formula mismatch')
    return dict(index=index, cokernel_size=g, gram_multiplier=index**2,
                theta_bound_verified=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
