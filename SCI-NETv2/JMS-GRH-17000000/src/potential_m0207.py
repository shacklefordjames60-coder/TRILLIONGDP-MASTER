"""Exact rational bounds for Jensen defects; no actual Xi workload."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def jensen_prefix(nodes, radius_squared=1):
    """Bounds for listed mapped zeros; completeness is not established.

    Each node is (squared modulus, multiplicity). The radius is squared.
    The elementary bound (x-1)/x <= log(x) <= x-1 avoids float arithmetic.
    """
    r = exact_q(radius_squared)
    if not 0 < r <= 1 or len(nodes) > 64:
        raise ValueError('Invalid radius or reference budget')
    lo = hi = Q(0)
    count = 0
    for p, m in nodes:
        p = exact_q(p)
        if type(m) is not int:
            raise TypeError('Exact integer multiplicity required')
        if p <= 0 or not 1 <= m <= 1024:
            raise ValueError('Invalid zero or multiplicity')
        if p < r:
            lo += m*(r-p)/(2*r)
            hi += m*(r-p)/(2*p)
            count += m
    return dict(lower=lo, listed_upper=hi, interior_count=count,
                completeness_verified=False, actual_xi_evaluated=False,
                universal_grh_verified=False, project_certified=False)


def zero_defect(delta, gamma):
    """Bounds for log(1/|p|) from one hypothetical right-half-strip zero."""
    d, g = map(exact_q, (delta, gamma))
    if not 0 <= d <= Q(1,2):
        raise ValueError('Outside right half-strip')
    a = (1-d)**2+g*g
    b = (1+d)**2+g*g
    return 2*d/b, 2*d/a


def height_tail_upper(height, count_constant, log_height_upper):
    """Conditional tail: N_all(Y)<=C Y log(Y) for Y>=height, log(height)<=L."""
    t, c, l = map(exact_q,(height,count_constant,log_height_upper))
    if t < 2 or c <= 0 or l <= 0:
        raise ValueError('Invalid external bound parameters')
    return dict(upper=4*c*(l+2)/t, premises_verified=False,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False)
