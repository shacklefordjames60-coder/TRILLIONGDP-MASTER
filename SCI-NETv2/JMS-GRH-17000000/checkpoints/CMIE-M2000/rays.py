"""Exact rational-slope spectral diagnostics; no universal GRH claim."""
from fractions import Fraction as Q
from math import gcd


def node(a, b=0):
    a, b = Q(a), Q(b)
    if a <= 0 or abs(b) > Q(1, 2):
        raise ValueError('outside strip')
    d = (a*a+b*b)**2
    return 16*(a*a-b*b)/d, -32*a*b/d


def norm2(z):
    return z[0]**2+z[1]**2


def complement(z):
    return 1-z[0], -z[1]


def envelope(p, q):
    if type(p) is not int or type(q) is not int or min(p,q)<1:
        raise ValueError('positive integer slope required')
    return Q(q,q+p)**q * Q(p,q+p)**p


def squared_score(z,p,q):
    envelope(p,q)
    return norm2(z)**q * norm2(complement(z))**p


def ray_certificate(z,p,q):
    b=envelope(p,q)
    s=squared_score(z,p,q)
    return {'p':p,'q':q,'reduced':gcd(p,q)==1,
            'exceeds_real_envelope':s>b*b,
            'classification':'SYNTHETIC_GEOMETRY_ONLY'}


def candidate_slopes(a,b,denominator=1,radius=2):
    z=node(a,b)
    if type(denominator) is not int or denominator<1 or type(radius) is not int or radius<0:
        raise ValueError('search domain')
    # |x|=16/(a^2+b^2), exactly rational for this inverse-square map.
    v=16/(Q(a)**2+Q(b)**2)
    center=((1-v)*denominator/v).__floor__()
    return [ray_certificate(z,p,denominator) for p in range(max(1,center-radius),center+radius+1)]


if __name__=='__main__':
    import json
    print(json.dumps(candidate_slopes(105,Q(1,2)),indent=2))
