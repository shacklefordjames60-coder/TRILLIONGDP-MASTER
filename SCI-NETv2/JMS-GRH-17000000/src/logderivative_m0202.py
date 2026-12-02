"""Exact local zero-pair identities. No actual xi evaluation or gate authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def pair_real_part(h, delta, v):
    """Real part from zeros 1/2 +/- delta + i*gamma; v=t-gamma."""
    h, delta, v = map(exact_q, (h, delta, v))
    if h <= 0 or delta < 0:
        raise ValueError('Require h>0 and delta>=0')
    den = ((h-delta)**2+v*v)*((h+delta)**2+v*v)
    if not den:
        raise ZeroDivisionError('Evaluation at a zero')
    return 2*h*(h*h+v*v-delta*delta)/den


def integrated_pair_units_pi(h, delta):
    """Integral over the full real v-axis, divided by pi; excludes poles."""
    h, delta = map(exact_q, (h, delta))
    if h <= 0 or delta < 0 or h == delta:
        raise ValueError('Require h>0, delta>=0, and no zero on the line')
    return 2 if h > delta else 0


def local_negative_witness(delta, radius, multiplicity, regular_bound):
    """Conditional witness left of a hypothetical zero in the right half-strip.

    Requires xi'/xi = multiplicity/(s-rho)+g(s), |Re g(s)|<=regular_bound
    on the supplied punctured disk of radius radius. Does not verify premises.
    """
    delta, radius, bound = map(exact_q, (delta, radius, regular_bound))
    if type(multiplicity) is not int:
        raise TypeError('Exact integer multiplicity required')
    if not 0 < delta < Q(1,2) or radius <= 0 or bound < 0 or multiplicity < 1:
        raise ValueError('Invalid witness parameters')
    step = min(delta/2, radius/2, Q(multiplicity)/(2*(bound+1)))
    upper = -Q(multiplicity)/step + bound
    return dict(step=step, h=delta-step, real_part_upper=upper,
                predicate='CONDITIONAL_NEGATIVE_REAL_PART', premises_verified=False,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
