"""JS-BSC: synthetic exact rational stability tests, not actual Xi zero checks."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import json
C=Counter()
def solve(A,b):
 n=len(b); M=[list(map(Q,row))+[Q(v)] for row,v in zip(A,b)]
 for i in range(n):
  p=next(j for j in range(i,n) if M[j][i]); M[i],M[p]=M[p],M[i]; v=M[i][i];M[i]=[a/v for a in M[i]]
  for j in range(n):
   if j!=i:
    v=M[j][i];M[j]=[a-v*b for a,b in zip(M[j],M[i])]
 return [row[-1] for row in M]
def inertia(A):
 M=[row[:] for row in A];n=len(M); neg=0
 for i in range(n):
  p=M[i][i];assert p!=0
  neg+=p<0
  for j in range(i+1,n):
   for k in range(i+1,n): M[j][k]-=M[j][i]*M[i][k]/p
 return neg
def mat(mu,d,s):return [[mu[i+j+s] for j in range(d)] for i in range(d)]
def pencil(K,H,t):return [[a-t*b for a,b in zip(k,h)] for k,h in zip(K,H)]
def form(A,v):return sum(v[i]*v[j]*A[i][j] for i in range(len(v)) for j in range(len(v)))
fixtures=0
for y in map(Q,['1/10','1/2','1','3','10']):
 for d in range(1,5):
  for variant in range(3):
   fixtures+=1
   xs=[y*(2+i+Q(variant,5)) for i in range(d)]; zs=sorted(1/(x*x+y*y) for x in xs)
   mu=[sum((1+(j+variant)%3)*z**(k+1) for j,z in enumerate(zs)) for k in range(2*d)]
   H,K=mat(mu,d,0),mat(mu,d,1)
   assert inertia(H)==0; C['exact_positive_hankel']+=1
   lam=1/sum(solve(H,[int(j==i) for j in range(d)])[i] for i in range(d))
   gap=min([zs[0],1/y**2-zs[-1]]+[b-a for a,b in zip(zs,zs[1:])]); eps=min(lam/(100*d),lam*gap/(100*d*(1+zs[-1])))
   E=d*eps; delta=E*(1+zs[-1])/(lam-E)
   assert delta<gap/4; C['disjoint_brackets']+=1
   for pattern in range(3):
    mh=[m+eps*(((k+pattern)%3)-1) for k,m in enumerate(mu)]; HH,KK=mat(mh,d,0),mat(mh,d,1)
    assert inertia(HH)==0;C['perturbed_positive_hankel']+=1
    for k,z in enumerate(zs):
     # exact inertia counts generalized eigenvalues less than each endpoint
     assert inertia(pencil(KK,HH,z-delta))==k; C['lower_inertia']+=1
     assert inertia(pencil(KK,HH,z+delta))==k+1; C['upper_inertia']+=1
    for v in product((-1,0,1),repeat=d):
     if not any(v):continue
     a=form(K,v)/form(H,v); b=form(KK,v)/form(HH,v)
     assert zs[0]<=a<=zs[-1] and abs(a-b)<=delta;C['rayleigh_perturbation']+=1
print(json.dumps(dict(classification='SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION',fixtures=fixtures,perturbed_fixtures=fixtures*3,counts=C,passed=sum(C.values())),indent=2))
