"""Exact tail certificates for an analytically specified positive Jacobi model."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def _model(c,s,rho):
    c,s,rho=map(exact_q,(c,s,rho))
    if not (c>0 and 0<s<1 and 0<=rho<=Q(1,2)):
        raise ValueError('Require c>0, 0<s<1, 0<=rho<=1/2')
    if any(max(abs(v.numerator),v.denominator)>10**6 for v in (c,s,rho)):
        raise ValueError('Model coordinate budget exceeded')
    return c,s,rho


def _order(n):
    if type(n) is not int or not 1<=n<=64:
        raise ValueError('Require integer order 1 through 64')


def _flags():
    return dict(reference_model=True,actual_xi_evaluated=False,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def tail(c,s,rho,n):
    """b_j=c*s^(2j), a_j=rho*c*s^(2j-1), j>=1."""
    c,s,rho=_model(c,s,rho); _order(n)
    total=c/(1-s*s); omitted=total*s**(2*n)
    cross=rho*c*s**(2*n-1)
    return dict(trace=total,retained_trace=total-omitted,omitted_trace=omitted,
                boundary_coupling=cross,trace_norm_upper=omitted+2*cross,
                operator_norm_upper=c*(1+2*rho),**_flags())


def determinant(c,s,rho,n,z):
    """Finite determinant by tridiagonal continuant; exact real argument."""
    c,s,rho=_model(c,s,rho); _order(n); z=exact_q(z)
    if max(abs(z.numerator),z.denominator)>10**6:
        raise ValueError('Argument budget exceeded')
    prev,cur=Q(1),1-z*c
    for j in range(1,n):
        prev,cur=cur,(1-z*c*s**(2*j))*cur-z*z*(rho*c*s**(2*j-1))**2*prev
    return cur


def disk_error(c,s,rho,n,radius):
    """Uniform complex disk bound from ordered eigenvalue trace deficit."""
    r=exact_q(radius); info=tail(c,s,rho,n); u=r*info['trace']
    if not 0<=u<=32 or max(abs(r.numerator),r.denominator)>10**6:
        raise ValueError('Require nonnegative radius and R*trace <=32 within budget')
    # exp(u) <= (1-u/64)^(-64) by -log(1-x)>=x.
    return r*info['omitted_trace']/(1-u/64)**64


def real_enclosure(c,s,rho,n,t):
    """For 0<=t and t*norm_bound<=1, determinant decreases to limit."""
    t=exact_q(t); info=tail(c,s,rho,n)
    if not 0<=t*info['operator_norm_upper']<=1:
        raise ValueError('Outside certified nonnegative factor region')
    d=determinant(c,s,rho,n,t); err=t*info['omitted_trace']
    return dict(finite_determinant=d,lower=max(Q(0),d-err),upper=d,
                error_upper=err,**_flags())
