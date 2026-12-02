"""Certified geometric trace-class model, not a zeta correspondence."""
from fractions import Fraction as Q
from math import prod


def rational(x):
    if type(x) not in (int,Q):
        raise TypeError('Exact rational required')
    x=Q(x)
    if abs(x.numerator)>10**6 or x.denominator>10**6:
        raise ValueError('Input magnitude budget exceeded')
    return x


def model(c,q):
    c,q=map(rational,(c,q))
    if c<=0 or not 0<q<1:
        raise ValueError('Require c>0 and 0<q<1')
    return c,q


def count(n):
    if type(n) is not int or not 1<=n<=128:
        raise ValueError('Reference order budget exceeded')
    return n


def flags():
    return dict(model='GEOMETRIC_DIAGONAL',zeta_correspondence_verified=False,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def disk_bound(c,q,radius,n):
    c,q=model(c,q); r=rational(radius); n=count(n)
    if r<0: raise ValueError('Nonnegative radius required')
    tail=c*q**n/(1-q); s=r*tail
    if s>=1: raise ValueError('Increase order: rational tail bound unavailable')
    majorant=prod((1+r*c*q**j for j in range(n)),start=Q(1))
    return dict(trace=c/(1-q),tail_trace=tail,radius=r,
                error_upper=majorant*s/(1-s),**flags())


def real_interval(c,q,z,n):
    c,q=model(c,q); z=rational(z); n=count(n)
    if not 0<=z*c<1: raise ValueError('Require 0<=zc<1')
    finite=prod((1-z*c*q**j for j in range(n)),start=Q(1))
    s=z*c*q**n/(1-q)
    return dict(finite=finite,interval=(finite*max(Q(0),1-s),finite),**flags())


def log_interval(c,q,z,m):
    c,q=model(c,q); z=rational(z); m=count(m)
    x=z*c
    if not 0<=x<1: raise ValueError('Require 0<=zc<1')
    partial=-sum((x**k/(k*(1-q**k)) for k in range(1,m+1)),Q(0))
    error=x**(m+1)/((m+1)*(1-q**(m+1))*(1-x))
    return dict(partial=partial,interval=(partial-error,partial),**flags())
