"""Exact bounded divisor decomposition and periodic covariance; no proof authority."""
from fractions import Fraction as Q
from math import gcd, lcm
from mobius_m0213 import mobius_prefix
from spectral_m0168 import exact_q


def divisor_decomposition(x, u, v):
    if any(type(t) is not int for t in (x,u,v)):
        raise TypeError('Exact integer inputs required')
    if not 1 <= x <= 128 or not 1 <= u <= x or not 1 <= v <= x:
        raise ValueError('Reference budget exceeded')
    mu = mobius_prefix(x)
    small = sum(mu[1:u+1])+sum(mu[1:v+1])
    first = sum(mu[a]*mu[b]*(x//(a*b)) for a in range(1,u+1)
                for b in range(1,min(v,x//a)+1))
    second = sum(mu[a]*mu[b]*(x//(a*b)) for a in range(u+1,x+1)
                 for b in range(v+1,x//a+1))
    total = small-first+second
    if total != sum(mu):
        raise ArithmeticError('Convolution identity mismatch')
    return dict(total=total,small=small,type_i=first,type_ii=second,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def periodic_covariance(q,r):
    if type(q) is not int or type(r) is not int:
        raise TypeError('Exact integer moduli required')
    if not 1 <= q <= 512 or not 1 <= r <= 512:
        raise ValueError('Reference budget exceeded')
    return Q(gcd(q,r)**2,12*q*r)


def period_variance(coefficients):
    """Full-period mean square, not an estimate on a short interval."""
    if not 1 <= len(coefficients) <= 64:
        raise ValueError('Reference budget exceeded')
    c = tuple(map(exact_q,coefficients))
    value = sum((a*b*periodic_covariance(q,r) for q,a in enumerate(c,1)
                 for r,b in enumerate(c,1)), Q(0))
    upper = Q(5*len(c),12)*max(map(abs,c))**2
    if not 0 <= value <= upper:
        raise ArithmeticError('Covariance bound mismatch')
    return dict(variance=value,upper=upper,local_interval_verified=False,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')
