"""Exact reference Gram optimization and correction of M0.208's target."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def log_ratio_bounds(k, terms=12):
    """Enclose log((k+1)/k) by the positive atanh series."""
    if type(k) is not int or type(terms) is not int:
        raise TypeError('Exact integer inputs required')
    if not 1 <= k <= 512 or not 1 <= terms <= 64:
        raise ValueError('Reference budget exceeded')
    z = Q(1, 2*k+1)
    lo = sum((2*z**(2*j+1)/(2*j+1) for j in range(terms)), Q(0))
    hi = lo + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return lo, hi


def normalized_floor(cells=1, terms=12):
    """Universal lower bound from independently minimizing each integer cell."""
    if type(cells) is not int or not 1 <= cells <= 512:
        raise ValueError('Invalid cell budget')
    lo = hi = Q(0)
    for k in range(1,cells+1):
        a,b = log_ratio_bounds(k,terms)
        lo += max(Q(0), 1-k*(k+1)*b*b)
        hi += 1-k*(k+1)*a*a
    return lo,hi


def minimize_gram(matrix, target_products, target_norm_squared):
    """Exact SPD quadratic minimizer for externally supplied inner products."""
    n = len(matrix)
    if not 1 <= n <= 32 or len(target_products) != n or any(len(r)!=n for r in matrix):
        raise ValueError('Invalid Gram dimensions')
    a = [[exact_q(x) for x in r] for r in matrix]
    b = [exact_q(x) for x in target_products]
    norm = exact_q(target_norm_squared)
    if norm < 0 or any(a[i][j]!=a[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Invalid Gram premises')
    rhs = b[:]
    for k in range(n):
        p = a[k][k]
        if p <= 0:
            raise ValueError('Gram matrix must be positive definite')
        for i in range(k+1,n):
            factor = a[i][k]/p
            for j in range(k+1,n):
                a[i][j] -= factor*a[k][j]
            rhs[i] -= factor*rhs[k]
            a[i][k] = Q(0)
    c = [Q(0)]*n
    for k in reversed(range(n)):
        c[k] = (rhs[k]-sum(a[k][j]*c[j] for j in range(k+1,n)))/a[k][k]
    error = norm-sum(x*y for x,y in zip(b,c))
    if error < 0:
        raise ValueError('Inconsistent target norm and products')
    return dict(coefficients=c, minimum=error, premises_verified=False,
                actual_xi_evaluated=False, convergence_proved=False,
                project_certified=False, authorization='DISABLED')
