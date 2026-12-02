"""Exact rational-frequency grouping and separated-frequency energy bounds."""
from fractions import Fraction as Q
from math import gcd
from spectral_m0168 import exact_q


def jordan_ratio(b):
    """J_2(b)/b^2, the coprime reciprocal-square density."""
    if type(b) is not int:
        raise TypeError('Exact integer denominator required')
    if not 1 <= b <= 512:
        raise ValueError('Reference budget exceeded')
    r = Q(1)
    n = b
    for p in range(2, b+1):
        if n % p == 0:
            r *= 1-Q(1,p*p)
            while n % p == 0:
                n //= p
    return r


def denominator_energy(coefficients):
    c = tuple(map(exact_q, coefficients))
    n = len(c)
    if not 1 <= n <= 64:
        raise ValueError('Reference budget exceeded')
    amplitudes = tuple(sum((c[k*b-1]/k for k in range(1,n//b+1)),Q(0))
                       for b in range(1,n+1))
    masses = tuple(jordan_ratio(b)*v*v/12 for b,v in enumerate(amplitudes,1))
    direct = sum((x*y*Q(gcd(i,j)**2,12*i*j) for i,x in enumerate(c,1)
                  for j,y in enumerate(c,1)), Q(0))
    if sum(masses,Q(0)) != direct:
        raise ArithmeticError('Grouped covariance identity mismatch')
    return dict(amplitudes=amplitudes,masses=masses,total=direct,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def separated_band(coefficients, cutoff, interval_length):
    """Montgomery-Vaughan bound for reduced denominators <= cutoff only."""
    if type(cutoff) is not int:
        raise TypeError('Exact integer cutoff required')
    t = exact_q(interval_length)
    r = denominator_energy(coefficients)
    if not 1 <= cutoff <= len(r['masses']) or t <= 0:
        raise ValueError('Invalid band parameters')
    low = sum(r['masses'][:cutoff],Q(0))
    high = r['total']-low
    return dict(low_period_mass=low,high_period_mass=high,
                low_interval_upper=(t+cutoff**2)*low,
                high_interval_upper=(t+len(r['masses'])**2)*high,
                full_interval_target_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
