"""Exact conditional bounds for Mertens tails and damped Mellin energy."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def mertens_tail_bound(theta, sigma, ordinate, constant, base):
    """Tail bound at X=base**denominator(sigma-theta), given |M|<=C*x**theta."""
    t,s,v,c = map(exact_q, (theta,sigma,ordinate,constant))
    if type(base) is not int:
        raise TypeError('Exact integer base required')
    gap = s-t
    if not 0 <= t <= 1 or gap <= 0 or s > 4 or c <= 0:
        raise ValueError('Invalid external power-bound parameters')
    if not 2 <= base <= 1024 or gap.denominator > 64:
        raise ValueError('Reference budget exceeded')
    return dict(cutoff=base**gap.denominator,
                upper=c*Q(1,base**gap.numerator)*(1+(s+abs(v))/gap),
                premises_verified=False, actual_xi_evaluated=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')


def mellin_energy_lower(sigma, ordinate, numerator_lower, denominator_upper):
    """Conditional lower bound for integral_0^1 |h_eta|^2 at nonpole s.

    Requires eta>0, numerator_lower<=|zeta(s)|, and
    denominator_upper>=|zeta(s+eta)|>0. No zeta evaluation is performed.
    """
    s,v,l,u = map(exact_q, (sigma,ordinate,numerator_lower,denominator_upper))
    if not Q(1,2) < s < 1 or l < 0 or u <= 0:
        raise ValueError('Invalid external Mellin premises')
    ratio = l/((s+abs(v))*u)
    tail = 1/max(1-s,abs(v))
    lower = (2*s-1)*max(Q(0),ratio-tail)**2
    return dict(lower=lower, premises_verified=False,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
