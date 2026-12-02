"""Exact synthetic Cayley-germ and Caratheodory matrix checks; no Xi workload."""
from fractions import Fraction as Q
from math import comb
from spectral_m0168 import exact_q


def mul(a, b):
    c = [Q(0)] * (len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def cayley_germ(poly, terms):
    """Taylor prefix of f'/f at w=(1+z)/(1-z), for supplied polynomial f."""
    if type(terms) is not int:
        raise TypeError('Exact integer term count required')
    if not 1 <= terms <= 65 or not 1 <= len(poly) <= 33:
        raise ValueError('Reference budget exceeded')
    p = [exact_q(x) for x in poly]
    if not p[-1]:
        raise ValueError('Require true polynomial degree')
    d = len(p)-1
    b = [Q(0)]*(d+1)
    for j,x in enumerate(p):
        v = mul([Q(comb(j,k)) for k in range(j+1)],
                [Q((-1)**k*comb(d-j,k)) for k in range(d-j+1)])
        for k,y in enumerate(v):
            b[k] += x*y
    if not b[0]:
        raise ValueError('Expansion point is a zero')
    # H=(1-z)/2 * (d+(1-z)B'/B).
    derivative = [k*b[k] for k in range(1,len(b))] or [Q(0)]
    num = mul([Q(1,2),Q(-1,2)], [d*x+y for x,y in zip(b,mul([Q(1),Q(-1)],derivative))]) if d else [Q(0)]
    a = []
    for k in range(terms):
        a.append(((num[k] if k<len(num) else 0)-sum(b[j]*a[k-j] for j in range(1,min(k,d)+1)))/b[0])
    return a


def caratheodory_prefix(coefficients):
    """PSD of finite real symmetric Toeplitz section, not global extension."""
    if not 1 <= len(coefficients) <= 65:
        raise ValueError('Reference budget exceeded')
    a = [exact_q(x) for x in coefficients]
    c = [a[0]]+[x/2 for x in a[1:]]
    n = len(c)
    matrix = [[c[abs(i-j)] for j in range(n)] for i in range(n)]
    psd = True
    for k in range(n):
        pivot = matrix[k][k]
        if pivot < 0 or (pivot == 0 and any(matrix[k][j] for j in range(k+1,n))):
            psd = False
            break
        if pivot:
            for i in range(k+1,n):
                for j in range(i,n):
                    matrix[i][j] -= matrix[i][k]*matrix[k][j]/pivot
                    matrix[j][i] = matrix[i][j]
    return dict(predicate='FINITE_PSD' if psd else 'FINITE_OBSTRUCTION',
                coefficient_bound=all(abs(x)<=2*a[0] for x in a[1:]) and a[0]>=0,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
