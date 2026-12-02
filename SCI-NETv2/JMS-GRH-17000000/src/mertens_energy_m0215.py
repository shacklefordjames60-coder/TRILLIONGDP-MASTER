"""Bounded exact dyadic energy arithmetic; no proof or execution authority."""
from fractions import Fraction as Q


def dyadic_blocks(increments):
    """Complete dyadic block energies from supplied steps of magnitude <=1."""
    a = tuple(increments)
    if not 1 <= len(a) <= 511 or (len(a)+1) & len(a):
        raise ValueError('Require 2**k-1 steps, at most 511')
    if any(type(x) is not int for x in a):
        raise TypeError('Exact integer steps required')
    if any(abs(x)>1 for x in a):
        raise ValueError('Invalid step')
    m = 0
    blocks = [Q(0)]*((len(a)+1).bit_length()-1)
    for n, x in enumerate(a,1):
        m += x
        blocks[n.bit_length()-1] += Q(m*m,n*(n+1))
    return tuple(blocks)


def weighted_prefix(blocks, q):
    """Enclose energy on complete supplied dyadic blocks for epsilon=1/q."""
    if type(q) is not int:
        raise TypeError('Exact integer q required')
    if not 1 <= q <= 64 or not 1 <= len(blocks) <= 64:
        raise ValueError('Reference budget exceeded')
    if any(type(b) not in (int,Q) for b in blocks):
        raise TypeError('Exact rational energies required')
    if any(b<0 for b in blocks):
        raise ValueError('Negative energy')
    lo = sum((Q(b,2**((k+1+q-1)//q)) for k,b in enumerate(blocks)),Q(0))
    hi = sum((Q(b,2**(k//q)) for k,b in enumerate(blocks)),Q(0))
    return dict(lower=lo,upper=hi,tail_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')


def conditional_tail(q, start, constant):
    """Tail upper bound if B_k <= C*2**floor(k/(2q)) for all k>=start."""
    if type(q) is not int or type(start) is not int or type(constant) not in (int,Q):
        raise TypeError('Exact inputs required')
    if not 1 <= q <= 64 or not 0 <= start <= 4096 or constant<0:
        raise ValueError('Invalid reference parameters')
    return dict(upper=Q(4*q*constant,2**(start//(2*q))),premises_verified=False,
                universal_grh_verified=False,project_certified=False,authorization='DISABLED')
