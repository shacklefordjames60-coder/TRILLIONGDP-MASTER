"""Exact rational relative determinant perturbation certificates."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q
from gram_bridge_m0227 import determinant
from distortion_m0234 import matrix, psd


def certificate(base, error, eta):
    """Check relative Loewner bounds and enclose log(det(G+E)/det(G))."""
    g, e = matrix(base), matrix(error)
    k = len(g)
    h = exact_q(eta)
    if len(e) != k or any(len(row) != k for row in g+e):
        raise ValueError('Require equal square matrices')
    if not 0 <= h < 1 or any(a[i][j] != a[j][i] for a in (g,e) for i in range(k) for j in range(k)):
        raise ValueError('Require symmetric matrices and 0 <= eta < 1')
    if any(determinant([row[:j] for row in g[:j]]) <= 0 for j in range(1,k+1)):
        raise ValueError('Base must be positive definite')
    for sign in (-1,1):
        if not psd([[h*g[i][j]+sign*e[i][j] for j in range(k)] for i in range(k)]):
            raise ValueError('Relative perturbation premise rejected')
    # Exact Gauss-Jordan solve G X = E.
    a = [list(x+y) for x,y in zip(g,e)]
    for j in range(k):
        pivot = next(i for i in range(j,k) if a[i][j])
        a[j],a[pivot] = a[pivot],a[j]
        v = a[j][j]
        a[j] = [x/v for x in a[j]]
        for i in range(k):
            if i != j:
                v = a[i][j]
                a[i] = [x-v*y for x,y in zip(a[i],a[j])]
    x = [row[k:] for row in a]
    t = sum((x[i][i] for i in range(k)),Q(0))
    q = sum((x[i][j]*x[j][i] for i in range(k) for j in range(k)),Q(0))
    ratio = determinant([[g[i][j]+e[i][j] for j in range(k)] for i in range(k)])/determinant(g)
    lo,hi = (1-h)**k,(1+h)**k
    if not lo <= ratio <= hi or not 0 <= q <= k*h*h:
        raise ArithmeticError('Certificate consistency failure')
    return dict(ratio=ratio,ratio_lower=lo,ratio_upper=hi,trace=t,trace_square=q,
                log_lower=t-q/(2*(1-h)),log_upper=t-q/(2*(1+h)),
                theta_bound_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
