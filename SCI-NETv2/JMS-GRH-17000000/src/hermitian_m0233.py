"""Exact quadratic exterior determinants and fractional ideal norms."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import gcd, lcm
from numberfield_m0232 import ring
from spectral_m0168 import exact_q


def exterior_bounds(d, rows):
    """Full-rank rectangular matrix over Q(sqrt(-d)), in basis (1,w)."""
    t,u,_=ring(d)
    a=tuple(tuple(tuple(map(exact_q,z)) for z in row) for row in rows)
    if not 1<=len(a)<=6 or not 1<=len(a[0])<=min(4,len(a)):
        raise ValueError('Reference matrix budget exceeded')
    n=len(a[0])
    if any(len(row)!=n for row in a) or any(len(z)!=2 for row in a for z in row):
        raise ValueError('Invalid matrix shape or coordinates')
    if any(abs(x.numerator)>10**9 or x.denominator>10**9 for row in a for z in row for x in z):
        raise ValueError('Coordinate budget exceeded')
    def mul(z,w):
        x,y=z; v,b=w
        return (x*v-u*y*b,x*b+y*v+t*y*b)
    def norm(z):
        x,y=z
        return x*x+t*x*y+u*y*y
    minors=[]
    for idx in combinations(range(len(a)),n):
        x=y=Q(0)
        for perm in permutations(range(n)):
            z=(Q(1),Q(0))
            for i,j in enumerate(perm): z=mul(z,a[idx[i]][j])
            sign=(-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
            x+=sign*z[0]; y+=sign*z[1]
        minors.append((x,y))
    gram=sum(map(norm,minors),Q(0))
    if not gram:
        raise ValueError('Full column rank required')
    den=lcm(*(x.denominator for z in minors for x in z))
    cols=[]
    for x,y in minors:
        x,y=int(den*x),int(den*y)
        cols.extend(((x,y),(-u*y,x+t*y)))
    g=0
    for (x,y),(v,b) in combinations(cols,2): g=gcd(g,x*b-y*v)
    ideal=Q(g,den**2)
    if not 0<ideal<=gram:
        raise ArithmeticError('Exterior norm inequality mismatch')
    return dict(hermitian_gram=gram,content_norm=ideal,
                embedding_product=gram**2,lower=ideal**2,
                square_identity=len(a)==n,project_certified=False,
                universal_grh_verified=False,authorization='DISABLED')
