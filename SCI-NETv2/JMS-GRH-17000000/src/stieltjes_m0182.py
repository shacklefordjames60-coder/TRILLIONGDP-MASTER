"""Exact bounded Pade and rational Stieltjes identity checks; no theorem authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def mul(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def trim(a):
    a = list(a)
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def pade(moments, d):
    """[d-1/d] for sum (-1)^k m_k z^k, exact prefix only."""
    if type(d) is not int:
        raise TypeError('Exact integer degree required')
    if not 1 <= d <= 16 or not 2*d <= len(moments) <= 65:
        raise ValueError('Invalid degree or moment count')
    s = [(-1)**k*exact_q(x) for k,x in enumerate(moments)]
    a = [[s[k-j] for j in range(1,d+1)]+[-s[k]] for k in range(d,2*d)]
    out = dict(predicate='UNRESOLVED_SINGULAR', numerator=None, denominator=None,
               universal_grh_verified=False, project_certified=False)
    for j in range(d):
        r = next((r for r in range(j,d) if a[r][j]),None)
        if r is None:
            return out
        a[j],a[r] = a[r],a[j]
        p = a[j][j]
        a[j] = [x/p for x in a[j]]
        for r in range(d):
            if r != j:
                p = a[r][j]
                a[r] = [x-p*y for x,y in zip(a[r],a[j])]
    den = [Q(1)]+[a[j][-1] for j in range(d)]
    prod = mul(den,s)
    num = trim(prod[:d])
    if any(prod[d:2*d]):
        raise ArithmeticError('Pade residual mismatch')
    return dict(out,predicate='EXACT_PREFIX_PADE',numerator=num,denominator=trim(den),
                matched_terms=2*d, extra_prefix_matches=not any(prod[2*d:len(s)]))


def rational_identity(numerator, denominator, nodes, weights):
    """Prove an identity for the supplied rational function, not an unknown F'/F."""
    if not 1 <= len(numerator) <= 33 or not 1 <= len(denominator) <= 33:
        raise ValueError('Invalid polynomial lengths')
    if not 1 <= len(nodes) <= 16 or len(nodes)!=len(weights):
        raise ValueError('Invalid witness length')
    p,q,x,w = ([exact_q(v) for v in seq] for seq in (numerator,denominator,nodes,weights))
    if q[0]==0 or len(set(x))!=len(x) or any(v<0 for v in x) or any(v<=0 for v in w):
        raise ValueError('Require regular origin, distinct nonnegative nodes, positive weights')
    den = [Q(1)]
    for v in x:
        den = mul(den,[Q(1),v])
    num = [Q(0)]*len(x)
    for i,weight in enumerate(w):
        part = [weight]
        for j,v in enumerate(x):
            if i!=j:
                part = mul(part,[Q(1),v])
        for j,v in enumerate(part):
            num[j] += v
    match = trim(mul(p,den))==trim(mul(q,num))
    return dict(predicate='EXACT_RATIONAL_STIELTJES_IDENTITY' if match else 'IDENTITY_MISMATCH',
                identity_verified=match, target_function_correspondence_verified=False,
                universal_grh_verified=False, project_certified=False)
