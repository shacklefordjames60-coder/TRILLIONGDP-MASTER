"""Digit-corrected lemniscate valuation bound and exact rescaling checks."""
from fractions import Fraction as Q
from math import comb, ceil
from cm_m0228 import derivative, _prime


def factorial_valuation(n, p):
    if type(n) is not int or not 0 <= n <= 4096 or not _prime(p):
        raise ValueError('Invalid reference arguments')
    m, v, digits = n, 0, 0
    while m:
        digits += m % p
        m //= p
        v += m
    if v != (n-digits)//(p-1):
        raise ArithmeticError('Legendre identity mismatch')
    return v, digits


def _vp(a, p):
    if not a:
        raise ValueError('Zero has infinite valuation')
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def log_rescaling(k, p):
    if type(k) is not int or not 0 <= k <= 1024 or not _prime(p) or p % 4 != 3:
        raise ValueError('Require bounded order and inert prime')
    m = 4*k+1
    j = _vp(m,p)
    v = _vp(comb(2*k,k),p)-j
    scaled = v+Q(m-1,p*p-1)
    if v < -(j//2) or scaled < 0:
        raise ArithmeticError('Rescaling inequality mismatch')
    return dict(log_coefficient_valuation=v, scaled_valuation=scaled, denominator_valuation=j)


def height_bound(n,p):
    if type(n) is not int or not 1 <= n <= 256 or not _prime(p) or p % 4 != 3:
        raise ValueError('Require bounded order and inert prime')
    v, digits = factorial_valuation(n,p)
    raw = v-Q(n-1,p*p-1)
    if raw != Q(n*p+1,p*p-1)-Q(digits,p-1):
        raise ArithmeticError('Digit correction mismatch')
    e = max(n//p,ceil(raw))
    a = derivative(n)
    if a % p**e:
        raise ArithmeticError('Derivative divisibility mismatch')
    return dict(lower=e, rescaled_lower=ceil(raw), digit_sum=digits,
                actual_valuation=_vp(a,p) if a else None,
                theta_bound_verified=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
