"""M0.172: bounded coefficient-to-moment interval algebra, not an xi evaluator.
All inputs are externally supplied. No gate, workload or certification authority.
"""
from fractions import Fraction as Q
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q
from moments_m0171 import finite_stieltjes


def as_interval(value):
    if type(value) is I:
        return value
    return I.point(exact_q(value))


def coefficient_moments(coefficients):
    """For F(z)=sum b_k z^k=prod(1+x_j z), b_0=1, enclose p_k=sum x_j^k.
    Returns [p_1,...,p_K]. Valid only with rigorous coefficient enclosures.
    Does not use or assume reality of individual x_j.
    """
    if not 2 <= len(coefficients) <= 65:
        raise ValueError('Require normalized prefix of degree 1..64')
    b = [as_interval(v) for v in coefficients]
    if b[0] != I.point(1):
        raise ValueError('Exact normalization b0=1 required')
    p = []
    for k in range(1,len(b)):
        value = b[k].scale((-1)**(k-1)*k)
        for j in range(1,k):
            value += (b[j]*p[k-j-1]).scale((-1)**(j-1))
        p.append(value)
    return p


def shifted_stieltjes(coefficients, dimension):
    """m_k=p_(k+1); exact fixtures only, no claims from interval midpoints."""
    if type(dimension) is not int:
        raise TypeError('Exact integer dimension required')
    if not 1 <= dimension <= 32 or len(coefficients) < 2*dimension+1:
        raise ValueError('Invalid dimension or insufficient coefficients')
    p = coefficient_moments(coefficients)
    out = dict(predicate='UNRESOLVED_INTERVAL_MOMENTS',
               premises_verified=False, xi_correspondence_verified=False,
               universal_grh_verified=False, project_certified=False)
    if any(v.lo != v.hi for v in p[:2*dimension]):
        return out
    check = finite_stieltjes([v.lo for v in p],dimension)
    return dict(out, **check)


def product_coefficients(nodes):
    """Exact real-node synthetic product; no actual zeta zero evaluations."""
    if not 1 <= len(nodes) <= 64:
        raise ValueError('Invalid or out-of-budget node count')
    b = [Q(1)]
    for node in nodes:
        x = exact_q(node)
        if not x:
            raise ValueError('Nonzero node required')
        b = b+[Q(0)]
        for j in range(len(b)-1,0,-1):
            b[j] += x*b[j-1]
    return b
