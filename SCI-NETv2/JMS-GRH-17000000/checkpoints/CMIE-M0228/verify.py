"""M0.228: finite arithmetic reference fixtures, not theorem certification.
Originator: James Marcelle Shackelford | TrillionGDP.
"""
import json, math, warnings
from collections import Counter
from sympy import Poly, Symbol, cyclotomic_poly, factor_list, primerange, kronecker_symbol
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
x=Symbol('x')

def units(m):
    return [a for a in range(m) if math.gcd(a,m)==1] if m>1 else [0]

def phi(m): return len(units(m))

def prime_power_split(n,p):
    a=1
    while n%p==0: a*=p; n//=p
    return a,n

def cycle_lengths(m,p):
    remaining=set(units(m)); lengths=[]
    while remaining:
        a=min(remaining); b=a; size=0
        while True:
            remaining.remove(b); size+=1; b=(b*p)%m
            if b==a: break
        lengths.append(size)
    return sorted(lengths)

def cyclotomic_case(n,p):
    a,m=prime_power_split(n,p)
    # Quotient by inertia is U(m), multiplication by Frobenius p.
    predicted=[(f,phi(a)) for f in cycle_lengths(m,p)]
    # Independent finite-field polynomial factorization, integral basis Z[zeta_n].
    _, factors=factor_list(cyclotomic_poly(n,x), modulus=p)
    observed=sorted((Poly(q,x).degree(),int(e)) for q,e in factors)
    predicted=sorted(predicted)
    return {'family':'cyclotomic','n':n,'p':p,'predicted':predicted,'observed':observed,
            'match':predicted==observed,'degree_conserved':sum(f*e for f,e in observed)==phi(n),
            'ramified':any(e>1 for _,e in observed)}

def quadratic_case(d,p):
    # Input d is squarefree and nontrivial, selected by the fixture list.
    D=d if d%4==1 else 4*d
    polynomial=x*x-x+(1-d)//4 if d%4==1 else x*x-d
    # Fundamental discriminant character includes the prime 2.
    chi=int(kronecker_symbol(D,p))
    expected={-1:[(2,1)],0:[(1,2)],1:[(1,1),(1,1)]}[chi]
    _, factors=factor_list(polynomial,modulus=p)
    observed=sorted((Poly(q,x).degree(),int(e)) for q,e in factors)
    return {'family':'quadratic','d':d,'D':D,'p':p,'predicted':expected,'observed':observed,
            'match':expected==observed,'degree_conserved':sum(f*e for f,e in observed)==2,
            'ramified':any(e>1 for _,e in observed)}

def run():
    primes=list(map(int,primerange(2,48)))
    rows=[cyclotomic_case(n,p) for n in range(1,41) for p in primes]
    rows += [quadratic_case(d,p) for d in [-23,-7,-5,-3,-2,-1,2,3,5,13,17] for p in primes]
    return {'classification':'FINITE_REFERENCE_FIXTURES_NOT_CERTIFIED','cases':len(rows),
            'matches':sum(r['match'] and r['degree_conserved'] for r in rows),
            'ramified_cases':sum(r['ramified'] for r in rows),
            'family_counts':dict(Counter(r['family'] for r in rows)),
            'approved_gates':0,'certified_artifacts':0,'rows':rows}
if __name__=='__main__':
    result=run(); print(json.dumps(result,indent=2)); raise SystemExit(result['matches']!=result['cases'])
