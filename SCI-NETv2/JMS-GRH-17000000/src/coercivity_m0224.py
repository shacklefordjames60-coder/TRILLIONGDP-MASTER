"""Exact finite reference for explicit midpoint coercivity; not an RH certificate."""
from fractions import Fraction as Q
from math import comb
from spectral_m0168 import exact_q


def hinge_residual(t):
    """Squared L2 distance of (x-t)_+ to affine functions on [0,1]."""
    t = exact_q(t)
    if not 0 <= t <= 1:
        raise ValueError('Hinge outside unit interval')
    a = 1-t
    direct = a**3/3-a**4/4-a**4*(1+2*t)**2/12
    closed = t**3*a**3/3
    if direct != closed:
        raise ArithmeticError('Hinge identity mismatch')
    return closed


def hinge_hs_squared():
    """Exact integral of hinge_residual, via polynomial expansion."""
    return sum((Q((-1)**j*comb(3,j),3*(4+j)) for j in range(4)),Q(0))


def rational_constants():
    """Conservative constants for the analytical proof in M0.224."""
    hs = hinge_hs_squared()
    if 64*hs >= Q(4,25) or 8 >= 9:
        raise ArithmeticError('Conservative norm bounds failed')
    gap = (1-Q(2,5))**2/4**2
    return dict(hinge_hs_squared=hs,operator_gap_lower=gap,
                energy_lower=gap/4,energy_upper=Q(6),
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def polynomial_k(coefficients):
    """Kp(u)=4 integral from u/2 to (u+1)/2 of p(t) dt."""
    c = tuple(map(exact_q, coefficients))
    if not 1 <= len(c) <= 33:
        raise ValueError('Reference polynomial budget exceeded')
    return tuple(sum((c[d]*Q(4*comb(d+1,j),(d+1)*2**(d+1))
                      for d in range(j,len(c))),Q(0)) for j in range(len(c)))


def polynomial_norm_squared(coefficients):
    c = tuple(map(exact_q, coefficients))
    if not 1 <= len(c) <= 33:
        raise ValueError('Reference polynomial budget exceeded')
    return sum((a*b/Q(i+j+1) for i,a in enumerate(c)
                for j,b in enumerate(c)),Q(0))
