"""Exact bound arithmetic; no actual xi workload or gate authority."""
from fractions import Fraction as Q
from math import factorial
from spectral_m0168 import exact_q


def radius_squared_lower(height):
    """Requires RH through supplied height and the classical critical strip."""
    t = exact_q(height)
    if t < 2:
        raise ValueError('Height must be at least two')
    return 1-2/t**2


def growth_upper(height):
    """Rational majorant of (1-2/T**2)**(-1/2), conditional on height evidence."""
    q = 1-radius_squared_lower(height)
    return 1+q


def cayley_radius_squared(delta, gamma):
    d,g = map(exact_q,(delta,gamma))
    if d == -1 and g == 0:
        raise ValueError('Cayley map undefined')
    return ((d-1)**2+g*g)/((d+1)**2+g*g)


def normalized_derivative_tail(j, q):
    """Upper bound for sum n>4**q of (log n)**j/(j! n**(3/2))."""
    if type(j) is not int or type(q) is not int:
        raise TypeError('Exact integer indices required')
    if not 0 <= j <= 64 or not max(1,2*j) <= q <= 4096:
        raise ValueError('Reference budget or monotone-tail condition violated')
    return sum((Q(2**(l+1)*(2*q)**(j-l),2**q*factorial(j-l))
                for l in range(j+1)),Q(0))
