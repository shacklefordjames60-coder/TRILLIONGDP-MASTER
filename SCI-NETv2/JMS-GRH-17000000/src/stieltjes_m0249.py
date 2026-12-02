"""Exact finite Stieltjes atom and determinant identity certificates."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def _flags():
    return dict(actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def _atoms(values):
    atoms = tuple((exact_q(x), exact_q(w)) for x,w in values)
    if len(atoms)>32 or any(not 0<=x<=1 or w<=0 for x,w in atoms):
        raise ValueError('Invalid atom data')
    if len({x for x,w in atoms}) != len(atoms):
        raise ValueError('Duplicate coordinates; combine masses first')
    return atoms


def atom_bounds(observation, mass, eta, gap):
    """Conditional enclosure; external support separation is required."""
    a,m,e,d = map(exact_q,(observation,mass,eta,gap))
    if not 0<=a<=m or e<=0 or d<=0:
        raise ValueError('Invalid observation, mass or separation')
    alpha = e**2/(d**2+e**2)
    lo = max(Q(0),(a-alpha*m)/(1-alpha))
    return dict(lower=lo, upper=a, gap_verified=False, **_flags())


def finite_atom(values,node,eta,gap):
    """Exact Poisson-kernel evaluation with checked finite support gap."""
    atoms = _atoms(values)
    x,e,d = map(exact_q,(node,eta,gap))
    if not 0<=x<=1 or e<=0 or d<=0:
        raise ValueError('Invalid node or separation')
    if any(y!=x and abs(y-x)<d for y,w in atoms):
        raise ValueError('Support separation not established')
    a = sum((w*e**2/((x-y)**2+e**2) for y,w in atoms),Q(0))
    m = sum((w for y,w in atoms),Q(0))
    result = atom_bounds(a,m,e,d)
    result.update(observation=a,gap_verified=True,finite_model=True)
    return result


def _mul(a,b):
    p = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            p[i+j] += x*y
    return tuple(p)


def determinant_identity(values,scale,coefficients):
    """Verify a supplied finite normalized polynomial, not an entire Xi function."""
    atoms = _atoms(values); c = exact_q(scale)
    f = tuple(map(exact_q,coefficients))
    if c<=0 or not 1<=len(f)<=129 or f[0]!=1 or f[-1]==0:
        raise ValueError('Invalid scale or normalized polynomial')
    if any(x==0 for x,w in atoms):
        raise ValueError('Zero atom cannot encode a positive eigenvalue')
    counts = tuple(w/(c*x) for x,w in atoms)
    if any(k.denominator!=1 or k<=0 for k in counts):
        raise ValueError('Noninteger spectral multiplicity')
    degree = sum(counts,Q(0))
    if degree>128 or degree!=len(f)-1:
        raise ValueError('Multiplicity degree mismatch or budget exceeded')
    p = (Q(1),)
    for (x,w),k in zip(atoms,counts):
        for _ in range(int(k)):
            p = _mul(p,(Q(1),-c*x))
    if p!=f:
        raise ValueError('Determinant polynomial identity mismatch')
    return dict(identity_verified=True,multiplicities=tuple(map(int,counts)),
                trace=sum((w for x,w in atoms),Q(0)),degree=int(degree),
                finite_model=True, **_flags())
