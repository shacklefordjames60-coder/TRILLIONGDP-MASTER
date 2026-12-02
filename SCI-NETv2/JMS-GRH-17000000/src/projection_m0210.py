"""Exact reference projection increments; not actual Xi or certification."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def projection_chain(matrix, products, norm_squared):
    """Sequential Schur elimination of a supplied SPD Gram matrix."""
    n = len(matrix)
    if not 1 <= n <= 32 or len(products) != n or any(len(row) != n for row in matrix):
        raise ValueError('Invalid dimensions')
    a = [[exact_q(x) for x in row] for row in matrix]
    b = [exact_q(x) for x in products]
    residual = exact_q(norm_squared)
    if residual < 0 or any(a[i][j] != a[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Invalid Gram premises')
    errors = [residual]
    steps = []
    for k in range(n):
        s, r = a[k][k], b[k]
        if s <= 0:
            raise ValueError('Gram matrix is not SPD')
        improvement = r*r/s
        residual -= improvement
        if residual < 0:
            raise ValueError('Inconsistent augmented Gram matrix')
        steps.append(dict(schur=s, correlation=r, improvement=improvement))
        errors.append(residual)
        for i in range(k+1,n):
            b[i] -= a[i][k]*r/s
            for j in range(i,n):
                a[i][j] -= a[i][k]*a[k][j]/s
                a[j][i] = a[i][j]
    return dict(steps=steps, errors=errors, premises_verified=False,
                actual_xi_evaluated=False, convergence_proved=False,
                project_certified=False, authorization='DISABLED')


def zero_dual_lower(sigma, gamma):
    """Conditional full-space BD squared distance lower bound at a hypothetical zero."""
    s, t = map(exact_q,(sigma,gamma))
    if not Q(1,2) < s < 1:
        raise ValueError('Require a right-half-strip zero premise')
    rho2 = s*s+t*t
    reflected2 = (1-s)**2+t*t
    return dict(lower=(2*s-1)*reflected2/rho2**2,
                zero_premise_verified=False, actual_xi_evaluated=False,
                convergence_proved=False, project_certified=False,
                authorization='DISABLED')
