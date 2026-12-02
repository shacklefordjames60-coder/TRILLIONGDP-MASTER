"""Exact rational Gaussian quadrature and conditional resolvent bounds."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q
from truncated_m0243 import _moments, feasibility


def _inner(p,q,m,shift=0):
    return sum((a*b*m[i+j+shift] for i,a in enumerate(p)
                for j,b in enumerate(q)),Q(0))


def _eval(p,t):
    v=Q(0)
    for a in reversed(p): v=v*t+a
    return v


def jacobi(values,order):
    m=_moments(values)
    if type(order) is not int or not 1<=order<=16 or len(m)<2*order:
        raise ValueError('Require order 1 through 16 and moments through 2n-1')
    if not feasibility(m)['feasible']:
        raise ValueError('Infeasible Hausdorff prefix')
    prev=[]; p=[Q(1)]; norms=[]; diag=[]; beta=[]
    for i in range(order):
        h=_inner(p,p,m)
        if h<=0: raise ValueError('Rank exhausted; use flat reconstruction')
        b=_inner(p,p,m,1)/h
        d=h/norms[-1] if i else Q(0)
        nxt=[Q(0)]+p
        for j,x in enumerate(p): nxt[j]-=b*x
        for j,x in enumerate(prev): nxt[j]-=d*x
        norms.append(h); diag.append(b); beta.append(d)
        prev,p=p,nxt
    # Multiplication matrix in the monic orthogonal basis, column convention.
    n=order
    K=tuple(tuple(diag[i] if i==j else Q(1) if i==j+1 else beta[j]
                  if j==i+1 else Q(0) for j in range(n)) for i in range(n))
    v=[Q(1)]+[Q(0)]*(n-1); replay=[]
    for _ in range(2*n):
        replay.append(m[0]*v[0])
        v=[sum((x*y for x,y in zip(row,v)),Q(0)) for row in K]
    if tuple(replay)!=m[:2*n]: raise ArithmeticError('Gaussian moment replay mismatch')
    denominator=tuple(reversed(p))
    numerator=tuple(sum((denominator[j]*m[i-j] for j in range(i+1)),Q(0)) for i in range(n))
    for i in range(n,2*n):
        if sum(denominator[j]*m[i-j] for j in range(n+1)):
            raise ArithmeticError('Pade coefficient mismatch')
    h_next=_inner(p,p,m) if len(m)>2*n else None
    if h_next is not None and h_next<0: raise ArithmeticError('Negative next norm')
    return dict(matrix=K,diagonal=tuple(diag),beta=tuple(beta[1:]),
                monic_polynomial=tuple(p),norms=tuple(norms),next_norm=h_next,
                numerator=numerator,denominator=denominator,replayed=tuple(replay),
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')


def resolvent_bounds(values,order,t):
    """Bounds valid for every positive representing measure of the prefix."""
    m=_moments(values); t=exact_q(t)
    if not 0<=t<1: raise ValueError('Require 0 <= t < 1')
    r=jacobi(m,order); d=_eval(r['denominator'],t)
    if d<=0: raise ArithmeticError('Nonpositive resolvent denominator')
    g=_eval(r['numerator'],t)/d
    h=r['next_norm']
    # Gaussian error is nonnegative by the squared annihilator identity.
    # Without h_n use moment matching and the geometric tail bound.
    e_lo=Q(0); e_hi=m[0]*t**(2*order)/(1-t)
    if h is not None:
        e_lo=h*t**(2*order)/d**2
        e_hi=min(e_hi,e_lo/(1-t))
    if e_lo>e_hi: raise ArithmeticError('Inconsistent residual bounds')
    return dict(quadrature=g,lower=g+e_lo,upper=g+e_hi,
                error_lower=e_lo,error_upper=e_hi,finite_prefix_only=True,
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
