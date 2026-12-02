"""Exact truncated Hausdorff feasibility and sharp single-atom mass; reference only."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def _moments(values):
    m = tuple(map(exact_q, values))
    if not 1 <= len(m) <= 33:
        raise ValueError('Require moment order 0 through 32')
    return m


def _blocks(m):
    n = len(m)-1
    r = n//2
    specs = (((0,1),r+1),((1,-1),r+1)) if n%2 else (((1,),r+1),((0,1,-1),r))
    return [(g, [[sum((c*m[i+j+k] for k,c in enumerate(g)),Q(0))
                  for j in range(d)] for i in range(d)]) for g,d in specs if d]


def _negative(a):
    """Return rational v with v^T a v < 0, or None for PSD."""
    n = len(a)
    if not n:
        return None
    for i in range(n):
        if a[i][i] < 0:
            return [Q(int(j==i)) for j in range(n)]
        if a[i][i] == 0:
            for j in range(n):
                if a[i][j]:
                    v = [Q(0)]*n
                    v[i],v[j] = Q(1),-a[i][j]/(1+abs(a[j][j]))
                    return v
    i = next((i for i in range(n) if a[i][i]>0),None)
    if i is None:
        return None
    ix = [j for j in range(n) if j!=i]
    p = a[i][i]
    s = [[a[j][k]-a[j][i]*a[i][k]/p for k in ix] for j in ix]
    w = _negative(s)
    if w is None:
        return None
    v = [Q(0)]*n
    for j,x in zip(ix,w):
        v[j]=x
    v[i]=-sum(a[i][j]*v[j] for j in ix)/p
    return v


def feasibility(values):
    m = _moments(values)
    for g,a in _blocks(m):
        v = _negative(a)
        if v is not None:
            poly = [Q(0)]*(2*len(v)+len(g)-2)
            for i,x in enumerate(v):
                for j,y in enumerate(v):
                    for k,c in enumerate(g):
                        poly[i+j+k]+=c*x*y
            value = sum(x*y for x,y in zip(poly,m))
            if value>=0:
                raise ArithmeticError('Invalid negative polynomial witness')
            return dict(feasible=False,witness=tuple(poly),expectation=value,
                        actual_xi_evaluated=False,universal_grh_verified=False)
    return dict(feasible=True,witness=None,expectation=None,
                actual_xi_evaluated=False,universal_grh_verified=False)


def _energy(a,v):
    """v^T A^+ v if v is in range(A), otherwise None; A is PSD."""
    i = next((i for i in range(len(a)) if a[i][i]>0),None)
    if i is None:
        return None if any(v) else Q(0)
    ix = [j for j in range(len(a)) if j!=i]
    p = a[i][i]
    s = [[a[j][k]-a[j][i]*a[i][k]/p for k in ix] for j in ix]
    w = [v[j]-a[j][i]*v[i]/p for j in ix]
    e = _energy(s,w)
    return None if e is None else v[i]**2/p+e


def atom_maximum(values,node):
    """Attained maximum mass at node among all measures for the finite prefix."""
    m = _moments(values)
    x = exact_q(node)
    if not 0<=x<=1 or not feasibility(m)['feasible']:
        raise ValueError('Require feasible prefix and node in [0,1]')
    bounds = [m[0]]
    for g,a in _blocks(m):
        weight = sum(c*x**k for k,c in enumerate(g))
        if not weight:
            continue
        e = _energy(a,[x**i for i in range(len(a))])
        bounds.append(Q(0) if e is None else 1/(weight*e))
    upper = min(bounds)
    residual = tuple(v-upper*x**i for i,v in enumerate(m))
    if not feasibility(residual)['feasible']:
        raise ArithmeticError('Extremal residual is infeasible')
    return dict(maximum_mass=upper,residual_moments=residual,
                attained_for_finite_prefix=True,actual_xi_evaluated=False,
                universal_grh_verified=False,project_certified=False,authorization='DISABLED')
