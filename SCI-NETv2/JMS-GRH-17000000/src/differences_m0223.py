"""Exact integrated midpoint differences for unit-cell step functions."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def midpoint_energy(values):
    """Integral of squared second differences over all admissible x,h."""
    v = tuple(map(exact_q, values))
    n = len(v)
    if not 1 <= n <= 512:
        raise ValueError('Reference budget exceeded')
    energy = Q(0)
    for i in range(n):
        for j in range(i+1, n):
            k, odd = divmod(i+j, 2)
            d = v[i]+v[j]-2*v[k]
            if odd:
                e = v[i]+v[j]-2*v[k+1]
                energy += (d*d+e*e)/4
            else:
                energy += d*d/2
    return dict(energy=energy, cells=n, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def forward_projection_bound(length, residual):
    """Upper bound A <= 15/2 * length * residual for continuous detrending."""
    l, d = map(exact_q, (length, residual))
    if l <= 0 or d < 0:
        raise ValueError('Invalid projection inputs')
    return Q(15,2)*l*d
