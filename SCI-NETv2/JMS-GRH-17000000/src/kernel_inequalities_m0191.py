"""Bounded normalized moment inequalities; no actual Xi or certification authority."""
from fractions import Fraction as Q
from math import factorial, comb
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q
from jensen_m0170 import root_certificate


def normalized_gamma(moments):
    """Unnormalized gamma_k=k! A_k/(2k)!; common positive A_0 cancels."""
    if not 1 <= len(moments) <= 65:
        raise ValueError('Moment prefix budget exceeded')
    a = [v if type(v) is I else I.point(exact_q(v)) for v in moments]
    if a[0].lo <= 0 or any(v.lo < 0 for v in a):
        raise ValueError('Require positive mass and nonnegative moments')
    return [v.scale(Q(factorial(k),factorial(2*k))) for k,v in enumerate(a)]


def turan(moments, shift):
    """Scaled Turan gap, with no denominator or midpoint assumption."""
    if type(shift) is not int:
        raise TypeError('Exact integer shift required')
    if not 0 <= shift <= len(moments)-3:
        raise ValueError('Insufficient moments')
    g = normalized_gamma(moments)
    a,b,c = g[shift:shift+3]
    gap = b.square()-a*c
    return dict(gap=gap, predicate='CONDITIONAL_NONNEGATIVE' if gap.lo>=0 else
                'CONDITIONAL_OBSTRUCTION' if gap.hi<0 else 'UNRESOLVED',
                actual_xi_evaluated=False, universal_grh_verified=False)


def cubic_discriminant(moments, shift):
    if type(shift) is not int:
        raise TypeError('Exact integer shift required')
    if not 0 <= shift <= len(moments)-4:
        raise ValueError('Insufficient moments')
    g = normalized_gamma(moments)
    d,c,b,a = [g[shift+j].scale(comb(3,j)) for j in range(4)]
    if a.lo <= 0:
        raise ValueError('Strictly positive leading coefficient required')
    disc = (a*b*c*d).scale(18)-(b.square()*b*d).scale(4)+b.square()*c.square()-(a*c.square()*c).scale(4)-(a.square()*d.square()).scale(27)
    return dict(discriminant=disc, predicate='CONDITIONAL_HYPERBOLIC' if disc.lo>=0 else
                'CONDITIONAL_NONREAL_ROOTS' if disc.hi<0 else 'UNRESOLVED',
                actual_xi_evaluated=False, universal_grh_verified=False, project_certified=False)


def quantifier_fixture(degree, shift):
    """gamma_0=2, gamma_n=1 for n>=1: eventual real-rootedness not universal."""
    if type(degree) is not int or type(shift) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= degree <= 32 or not 0 <= shift <= 128:
        raise ValueError('Fixture budget exceeded')
    return root_certificate([comb(degree,j)*(2 if shift+j==0 else 1) for j in range(degree+1)])
