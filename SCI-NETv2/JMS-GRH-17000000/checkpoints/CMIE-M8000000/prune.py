"""Discard summands only after a directed comparison against a retained reference."""
from mpmath import iv
import math

def log_endpoint(v):
    _,m,e,_=v._mpi_[0]
    return math.log(m)+e*math.log(2) if m else -math.inf

def prune(rows,start,end,bits=240):
    if not rows or not 0<start<=end or bits<1:raise ValueError('scope')
    mid=(start+end)//2
    idx=max(range(len(rows)),key=lambda i:log_endpoint(rows[i][0])+mid*log_endpoint(rows[i][1]))
    w0,b0=rows[idx]; assert w0.a>0 and b0.a>0
    ref=[w0.a*b0.a**k for k in (start,end)]
    eps=iv.mpf(2)**(-bits)
    keep=[];removed=0
    for i,(w,b) in enumerate(rows):
        if not w.a>=0 or not b.a>=0:raise ValueError('negative interval')
        if i!=idx and all((w.b*b.b**k).b <= (r*eps).a for k,r in zip((start,end),ref)):
            removed+=1
        else:keep.append((w,b))
    # Ratio to reference is geometric in k, hence max at an endpoint.
    # Each omitted upper contribution <= eps * retained lower reference.
    return keep,1+removed*eps,removed
