"""Exact determinant cross-check of formal S-fractions. No Xi or release authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def determinant(matrix):
    n = len(matrix)
    if n > 33 or any(len(row) != n for row in matrix):
        raise ValueError('Square matrix of order at most 33 required')
    a = [[exact_q(v) for v in row] for row in matrix]
    det = Q(1)
    for k in range(n):
        r = next((i for i in range(k,n) if a[i][k]), None)
        if r is None:
            return Q(0)
        if r != k:
            a[k], a[r] = a[r], a[k]
            det = -det
        p = a[k][k]
        det *= p
        for i in range(k+1,n):
            c = a[i][k]/p
            for j in range(k+1,n):
                a[i][j] -= c*a[k][j]
            a[i][k] = Q(0)
    return det


def determinant_coefficients(moments):
    """Recover coefficients until first nonpositive coefficient or singularity.

    A finite positive prefix is not a global Stieltjes certificate.
    """
    if not 1 <= len(moments) <= 65:
        raise ValueError('Reference budget is 1..65 moments')
    m = [exact_q(v) for v in moments]
    d, e = [Q(1)], [Q(1)]
    for n in range(1,(len(m)+1)//2+1):
        d.append(determinant([[m[i+j] for j in range(n)] for i in range(n)]))
        if 2*n <= len(m):
            e.append(determinant([[m[i+j+1] for j in range(n)] for i in range(n)]))
    alpha = []
    status = 'POSITIVE_PREFIX'
    if m[0] <= 0:
        status = 'ZERO_MASS_PREFIX' if not any(m) else 'MASS_OBSTRUCTION'
    else:
        for k in range(1,len(m)):
            n = (k+1)//2
            if k%2:
                num, den = d[n-1]*e[n], d[n]*e[n-1]
            else:
                num, den = d[n+1]*e[n-1], d[n]*e[n]
            if not den:
                status = 'UNRESOLVED_ZERO_DENOMINATOR'
                break
            v = num/den
            if not v:
                status = 'UNRESOLVED_ZERO_COEFFICIENT'
                break
            alpha.append(v)
            if v < 0:
                status = 'NEGATIVE_COEFFICIENT'
                break
    return dict(predicate=status, mass=m[0], ordinary=d, shifted=e,
                coefficients=alpha, actual_xi_evaluated=False,
                universal_grh_verified=False, project_certified=False)
