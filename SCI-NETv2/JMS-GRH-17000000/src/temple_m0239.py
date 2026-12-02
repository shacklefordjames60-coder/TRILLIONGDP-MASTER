"""Exact Kato-Temple and finite positive compression bounds; reference only."""
from fractions import Fraction as Q
from pencil_m0237 import _prepare, _shift
from residual_m0238 import eigenpair
from spectral_m0168 import exact_q
from inertia_m0236 import symmetric, _counts, enclose


def _flags():
    return dict(theta_bound_verified=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def temple(a,b,v,lower,upper):
    a,b=_prepare(a,b)
    l,u=map(exact_q,(lower,upper))
    if l>=u: raise ValueError('Require open interval')
    nl,zl,_=_shift(a,b,l); nu,_,_=_shift(a,b,u)
    if nu-nl-zl!=1: raise ValueError('Require exactly one interior eigenvalue')
    v=tuple(v)
    mu=eigenpair(a,b,v,0)['rayleigh']
    if not l<mu<u: raise ValueError('Rayleigh quotient outside interval')
    e2=eigenpair(a,b,v,mu)['residual_squared']
    lo=max(l,mu-e2/(u-mu)); hi=min(u,mu+e2/(mu-l))
    if lo>hi: raise ArithmeticError('Empty Temple enclosure')
    # Direct independent spectral-count check of the closed result.
    nlo,_,_=_shift(a,b,lo); nhi,zhi,_=_shift(a,b,hi)
    index=nl+zl+1
    if not nlo<index<=nhi+zhi: raise ArithmeticError('Target spectrum outside enclosure')
    return dict(rayleigh=mu,residual_squared=e2,interval=(lo,hi),
                target_index=index,**_flags())


def compression(a,rank,steps=32):
    """Finite PSD surrogate: Ritz lower and norm-tail upper bounds."""
    a=symmetric(a); n=len(a)
    if type(rank) is not int or not 1<=rank<=n:
        raise ValueError('Invalid compression rank')
    if _counts(a,Q(0))[0]: raise ValueError('Positive semidefinite operator required')
    head=tuple(row[:rank] for row in a[:rank])
    tail=tuple(tuple(Q(0) if i<rank and j<rank else x for j,x in enumerate(row)) for i,row in enumerate(a))
    eta=max(sum(map(abs,row)) for row in tail)
    ritz=tuple(reversed(enclose(head,steps)['intervals']))
    intervals=tuple((max(Q(0),lo),hi+eta) for lo,hi in ritz)
    # Verify finite full-matrix spectral counts at all enclosure endpoints.
    for k,(lo,hi) in enumerate(intervals,1):
        if _counts(a,lo)[2]+_counts(a,lo)[1]<k or _counts(a,hi)[2]>=k:
            raise ArithmeticError('Compression enclosure mismatch')
    if rank<n and _counts(a,eta)[2]>rank:
        raise ArithmeticError('Omitted eigenvalue bound mismatch')
    return dict(tail_norm_upper=eta,intervals=intervals,
                omitted_eigenvalue_upper=eta if rank<n else None,
                finite_surrogate=True,infinite_operator_verified=False,**_flags())
