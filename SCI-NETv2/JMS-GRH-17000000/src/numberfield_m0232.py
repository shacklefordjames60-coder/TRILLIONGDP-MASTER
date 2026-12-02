"""Exact imaginary quadratic lattice models; no theta-lift proof authority."""
from math import gcd, isqrt
from lattice_m0231 import _minor_gcd
from gram_bridge_m0227 import determinant


def ring(d):
    """Integral basis 1,w for Q(sqrt(-d)), d positive squarefree."""
    if type(d) is not int or not 1 <= d <= 4096 or any(d % (j*j)==0 for j in range(2,isqrt(d)+1)):
        raise ValueError('Require bounded positive squarefree radicand')
    return (1,(d+1)//4,-d) if d%4==3 else (0,d,-4*d)


def multiplication(d, z):
    t,u,_=ring(d)
    a,b=z
    if any(type(x) is not int or abs(x)>10**6 for x in (a,b)):
        raise ValueError('Require bounded integer coordinates')
    return ((a,-b*u),(b,a+b*t))


def principal_index(d, alpha, beta):
    """Index of {x: alpha*x belongs to beta O_K}, beta nonzero."""
    a,b=multiplication(d,alpha),multiplication(d,beta)
    norm=int(determinant(b))
    if norm<=0:
        raise ValueError('Nonzero modulus required')
    g=_minor_gcd(tuple(x+y for x,y in zip(a,b)),2)
    if not g or norm%g:
        raise ArithmeticError('Ideal index mismatch')
    index=norm//g
    disc=abs(ring(d)[2])
    return dict(index=index,modulus_norm=norm,sum_ideal_norm=g,
                normalized_gram_determinant=disc*index**2,
                theta_bound_verified=False,project_certified=False,
                universal_grh_verified=False,authorization='DISABLED')


def splitting(d,p):
    """(ramification index,residue degree) pairs for primes over p."""
    t,u,_=ring(d)
    if type(p) is not int or not 2<=p<=257 or any(p%j==0 for j in range(2,isqrt(p)+1)):
        raise ValueError('Require bounded prime')
    roots=sum((x*x-t*x+u)%p==0 for x in range(p))
    return ((1,2),) if roots==0 else ((2,1),) if roots==1 else ((1,1),(1,1))


def scalar_index(d,p,k,rank):
    """Index of p^k O_K^rank via local lengths; independent rational check."""
    pairs=splitting(d,p)
    if type(k) is not int or type(rank) is not int or not 0<=k<=64 or not 1<=rank<=32:
        raise ValueError('Invalid scalar quotient budget')
    exponent=sum(f*e*k*rank for e,f in pairs)
    if exponent!=2*k*rank:
        raise ArithmeticError('Local degree accounting mismatch')
    return p**exponent
