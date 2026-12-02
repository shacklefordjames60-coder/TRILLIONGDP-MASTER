"""Exact residual and separated invariant-subspace bounds; reference only."""
from fractions import Fraction as Q
from distortion_m0234 import matrix
from pencil_m0237 import _prepare, _shift
from spectral_m0168 import exact_q


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    return tuple(tuple(sum((x*y for x,y in zip(row,col)),Q(0))
                       for col in transpose(b)) for row in a)


def subtract(a,b):
    return tuple(tuple(x-y for x,y in zip(ar,br)) for ar,br in zip(a,b))


def solve(a,b):
    n=len(a)
    aug=[list(x+y) for x,y in zip(a,b)]
    for j in range(n):
        pivot=next((i for i in range(j,n) if aug[i][j]),None)
        if pivot is None: raise ValueError('Singular solve')
        aug[j],aug[pivot]=aug[pivot],aug[j]
        d=aug[j][j]; aug[j]=[x/d for x in aug[j]]
        for i in range(n):
            if i!=j:
                d=aug[i][j]; aug[i]=[x-d*y for x,y in zip(aug[i],aug[j])]
    return tuple(tuple(row[n:]) for row in aug)


def _flags():
    return dict(theta_bound_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')


def eigenpair(a,b,v,shift):
    a,b=_prepare(a,b)
    v=matrix([[x] for x in v]); t=exact_q(shift)
    if len(v)!=len(a): raise ValueError('Vector dimension mismatch')
    av,bv=multiply(a,v),multiply(b,v)
    mass=multiply(transpose(v),bv)[0][0]
    if mass<=0: raise ValueError('Nonzero vector required')
    r=subtract(av,tuple((t*row[0],) for row in bv))
    eps2=multiply(transpose(r),solve(b,r))[0][0]/mass
    rayleigh=multiply(transpose(v),av)[0][0]/mass
    if eps2<0: raise ArithmeticError('Negative residual norm')
    return dict(residual_squared=eps2,rayleigh=rayleigh,exact_eigenpair=eps2==0,**_flags())


def subspace(a,b,basis,lower,upper,gap):
    """Certify a target cluster, Ritz containment and squared angle bound."""
    a,b=_prepare(a,b); x=matrix(basis)
    l,u,g=map(exact_q,(lower,upper,gap))
    n,k=len(a),len(x[0])
    if len(x)!=n or not 1<=k<=n or l>u or g<=0:
        raise ValueError('Invalid subspace or cluster bounds')
    ax,bx=multiply(a,x),multiply(b,x)
    s,c=multiply(transpose(x),bx),multiply(transpose(x),ax)
    _prepare(c,s)  # validates full rank in B metric
    nl,zl,_=_shift(a,b,l); nu,zu,_=_shift(a,b,u)
    left,zleft,_=_shift(a,b,l-g); right,_,_=_shift(a,b,u+g)
    if nu+zu-nl!=k or right-left-zleft!=k:
        raise ValueError('Target multiplicity or exterior separation rejected')
    if _shift(c,s,l)[0] or _shift(c,s,u)[2]:
        raise ValueError('Ritz spectrum not contained in target interval')
    m=solve(s,c)
    r=subtract(ax,multiply(bx,m))
    f=solve(s,multiply(transpose(r),solve(b,r)))
    residual2=sum((f[i][i] for i in range(k)),Q(0))
    if residual2<0: raise ArithmeticError('Negative residual norm')
    angle2=min(Q(k),residual2/g**2)
    return dict(rank=k,residual_frobenius_squared=residual2,
                sin_theta_frobenius_squared_upper=angle2,
                projector_frobenius_squared_upper=2*angle2,
                projector_operator_squared_upper=min(Q(1),angle2),
                exact_invariant=residual2==0,**_flags())
