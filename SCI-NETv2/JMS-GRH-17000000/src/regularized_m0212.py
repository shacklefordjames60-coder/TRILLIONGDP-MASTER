"""Exact rational ridge residual bounds for supplied Gram enclosures."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def ridge_bounds(matrix, products, matrix_radius, product_radius, candidate, epsilon, norm=1):
    """Conditional enclosure of the ridge minimum; external Gram premises required."""
    n = len(matrix)
    if not 1 <= n <= 32 or any(len(v) != n for v in (products, product_radius, candidate, matrix_radius)):
        raise ValueError('Invalid dimensions')
    if any(len(row) != n for row in list(matrix)+list(matrix_radius)):
        raise ValueError('Invalid matrix dimensions')
    m, e = ([[exact_q(x) for x in row] for row in a] for a in (matrix, matrix_radius))
    b, f, c = ([exact_q(x) for x in a] for a in (products, product_radius, candidate))
    eps, norm = map(exact_q, (epsilon, norm))
    if eps <= 0 or norm < 0 or any(x < 0 for x in f):
        raise ValueError('Invalid penalty, norm or radius')
    if any(e[i][j] < 0 or e[i][j] != e[j][i] or m[i][j] != m[j][i] for i in range(n) for j in range(n)):
        raise ValueError('Invalid symmetric enclosure')
    ac = [sum(m[i][j]*c[j] for j in range(n))+eps*c[i] for i in range(n)]
    err = [f[i]+sum(e[i][j]*abs(c[j]) for j in range(n)) for i in range(n)]
    value = norm+sum(c[i]*(ac[i]-2*b[i]) for i in range(n))
    uncertainty = sum(abs(c[i])*(err[i]+f[i]) for i in range(n))
    residual2 = sum((abs(b[i]-ac[i])+err[i])**2 for i in range(n))
    lo = max(Q(0), value-uncertainty-residual2/eps)
    hi = min(norm, value+uncertainty)
    if lo > hi:
        raise ValueError('Inconsistent Gram enclosure premises')
    return dict(lower=lo, upper=hi, residual_squared_upper=residual2,
                objective_uncertainty=uncertainty, premises_verified=False,
                actual_xi_evaluated=False, convergence_proved=False,
                project_certified=False, authorization='DISABLED')
