"""Exact lemniscate and quadratic Frobenius models, not theta-lift verification."""
from fractions import Fraction as Q
from math import factorial, gcd, isqrt


def _prime(p):
    return type(p) is int and 3 <= p <= 257 and p % 2 and all(p % j for j in range(3,isqrt(p)+1,2))


def derivative_pair(n):
    """D^n x = P(x)+y Q(x), y^2=1-x^4, D x=y, D y=-2x^3."""
    if type(n) is not int or not 0 <= n <= 256:
        raise ValueError('Invalid reference derivative order')
    a,b = {1:1},{}
    for _ in range(n):
        c,d = {},{}
        for k,v in a.items():
            if k:
                d[k-1]=k*v
        for k,v in b.items():
            if k:
                c[k-1]=c.get(k-1,0)+k*v
            c[k+3]=c.get(k+3,0)-(k+2)*v
        a,b = {k:v for k,v in c.items() if v},{k:v for k,v in d.items() if v}
    return a,b


def derivative(n):
    a,b=derivative_pair(n)
    return a.get(0,0)+b.get(0,0)


def inert_bound(n,p):
    """Proved weaker bound floor(n/p), not the sharp CM theta bound."""
    if not _prime(p) or p%4!=3 or type(n) is not int or not 0<=n<=256:
        raise ValueError('Require bounded order and inert odd prime')
    a=derivative(n)
    e=n//p
    if a%p**e:
        raise ArithmeticError('Inert divisibility mismatch')
    return dict(derivative=a,exponent_lower=e,theta_bound_verified=False,
                universal_grh_verified=False,project_certified=False,authorization='DISABLED')


def quadratic_frobenius(a,b,d,p,h):
    """Power in F_p[t]/(t^2+d), compared with inert conjugation."""
    if any(type(v) is not int for v in (a,b,d,h)) or not _prime(p):
        raise ValueError('Exact integers and bounded odd prime required')
    if d<=0 or not 1<=h<=32 or pow(-d,(p-1)//2,p)!=p-1:
        raise ValueError('Require inert prime and bounded exponent')
    def mul(z,w):
        x,y=z; u,v=w
        return ((x*u-d*y*v)%p,(x*v+y*u)%p)
    k=p**h; z=(a%p,b%p); r=(1,0)
    while k:
        if k&1: r=mul(r,z)
        z=mul(z,z); k//=2
    expected=(a%p,((-1)**h*b)%p)
    if r!=expected:
        raise ArithmeticError('Frobenius mismatch')
    return r


def gaussian_term(n):
    """Squared Fock norm of the nth Taylor monomial, exactly rational."""
    return Q(derivative(n)**2,factorial(n))
