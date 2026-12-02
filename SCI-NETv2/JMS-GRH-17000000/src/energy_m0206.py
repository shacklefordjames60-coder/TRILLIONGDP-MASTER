"""Exact finite energy bounds; supplied premises are not Xi certificates."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def weighted_prefix(coefficients, tail_abs_upper=None):
    """Partial normalized weighted disk energy for a real Taylor prefix."""
    if not 1 <= len(coefficients) <= 65:
        raise ValueError('Reference budget exceeded')
    a = [exact_q(v) for v in coefficients]
    n = len(a)
    lower = sum((v*v/Q((k+1)*(k+2)) for k,v in enumerate(a)), Q(0))
    upper = None
    if tail_abs_upper is not None:
        b = exact_q(tail_abs_upper)
        if b < 0:
            raise ValueError('Negative tail bound')
        upper = lower + b*b/(n+1)
    return dict(lower=lower, upper=upper, tail_premise_verified=False,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def pole_circle_energy(p, r):
    """Exact circle mean of |1/(z-p)|^2 for real 0<p<1; not Taylor energy outside p."""
    p,r = map(exact_q,(p,r))
    if not 0 < p < 1 or not 0 <= r < 1 or p == r:
        raise ValueError('Invalid circle or pole on circle')
    return 1/abs(r*r-p*p)


def pole_annulus_lower(pole_modulus_upper, residue_modulus_lower, regular_upper, radius, rings):
    """Conditional lower weighted area energy on dyadic annuli around a simple pole."""
    p,c,b,d = map(exact_q,(pole_modulus_upper,residue_modulus_lower,regular_upper,radius))
    if type(rings) is not int:
        raise TypeError('Exact integer ring count required')
    if not 0 <= p < 1 or c <= 0 or b < 0 or d <= 0 or p+d >= 1 or 2*b*d > c or not 1 <= rings <= 4096:
        raise ValueError('Invalid local premises or reference budget')
    return dict(lower=Q(rings)*c*c*(1-(p+d)**2)/4,
                premises_verified=False, actual_xi_evaluated=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')
