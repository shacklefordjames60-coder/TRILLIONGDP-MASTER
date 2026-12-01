"""Bounded rational transcendental and Xi kernel cell reference; no gate authority."""
from fractions import Fraction as Q
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q

BITS = 80
SCALE = 1 << BITS


def outward(a):
    lo, hi = a.lo*SCALE, a.hi*SCALE
    return I(Q(lo.numerator//lo.denominator, SCALE),
             Q(-((-hi.numerator)//hi.denominator), SCALE))


def atan_inverse(q, terms=24):
    if type(q) is not int or type(terms) is not int:
        raise TypeError('Exact integer indices required')
    if not 2 <= q <= 256 or not 1 <= terms <= 64:
        raise ValueError('Invalid or out-of-budget arctangent parameters')
    s = sum((Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(terms)),Q(0))
    t = s+Q((-1)**terms,(2*terms+1)*q**(2*terms+1))
    return I(min(s,t),max(s,t))


def pi_interval():
    # Machin identity and alternating-series enclosure.
    return outward(atan_inverse(5).scale(16)-atan_inverse(239).scale(4))


def exp_point(x):
    """Rational enclosure; positive arguments <=256, negative cutoff at -256."""
    x = exact_q(x)
    if x > 256:
        raise ValueError('Positive exponent out of budget')
    if x <= -256:
        # e > 2, and hence e**x <= 2**(-256).
        return I(Q(0),Q(1,2**256))
    if x == 0:
        return I.point(1)
    y = abs(x)
    shifts = 0
    while y > Q(1,2):
        y /= 2
        shifts += 1
    term = total = Q(1)
    for k in range(1,33):
        term = term*y/k
        total += term
    first = term*y/33
    upper = total+first/(1-y/34)
    a = outward(I(total,upper))
    for _ in range(shifts):
        a = outward(a.square())
    return outward(a.reciprocal()) if x < 0 else a


def exp_interval(a):
    if type(a) is not I:
        raise TypeError('Exact interval required')
    return I(exp_point(a.lo).lo,exp_point(a.hi).hi)


def kernel_term_cell(n, left, right):
    """Enclose one K_n on a closed cell in [0,4]; bounded reference only."""
    if type(n) is not int:
        raise TypeError('Exact integer index required')
    a,b = map(exact_q,(left,right))
    if not 1 <= n <= 32 or not 0 <= a <= b <= 4:
        raise ValueError('Invalid or out-of-budget kernel cell')
    u = I(a,b)
    p = pi_interval().scale(n*n)
    y = exp_interval(u.scale(2))
    factor = p*y.scale(2)-I.point(3)
    if factor.lo <= 0:
        raise ArithmeticError('Kernel positivity not established')
    return outward(p*exp_interval(u.scale(Q(5,2)))*factor*exp_interval(-(p*y)))
