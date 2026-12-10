"""JS-CCE: synthetic exact rational contour envelope checks, not actual Xi zeros."""
from fractions import Fraction as Q
from math import comb
from collections import Counter
import json

def mul(a,b):
 c=[Q(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def poly(nodes):
 c=[Q(1)]
 for z in nodes:c=mul(c,[Q(1),-z])
 return c
def env(a,r):return sum(abs(v)*r**i for i,v in enumerate(a))
def deriv(a):return [i*a[i] for i in range(1,len(a))]
def prod(a):
 b=Q(1)
 for v in a:b*=v
 return b
def bound(exact,approx,nremove,r):
 g,p=poly(exact),poly(approx)
 e=[a-b for a,b in zip(g,p)]
 eta0,eta1=env(e,r),env(deriv(e),r)
 L=prod(abs(1-r*y) for y in approx)
 assert L>eta0
 U=env(deriv(p),r)
 E=(eta1+U*eta0/L)/(L-eta0)
 for x,y in zip(exact[:nremove],approx[:nremove]):
  delta=abs(x-y); gap=abs(1-r*y)
  assert gap>r*delta
  E+=delta/(gap*(gap-r*delta))
 assert all(r*y>1 for y in exact[:nremove]+approx[:nremove])
 assert all(r*y<1 for y in exact[nremove:]+approx[nremove:])
 return E,eta0,L

def main():
 C=Counter();fixtures=0
 for r in map(Q,['1/2','1','2','4']):
  for removed in (1,2,3):
   for retained in (1,2,4):
    for power in (8,16,32):
     z=[Q(2+i,1)/r for i in range(removed)]+[Q(1,3+i)/r for i in range(retained)]
     zh=[y*(1+Q((-1)**i,10**power)) for i,y in enumerate(z)]
     E,eta,L=bound(z,zh,removed,r);fixtures+=1
     assert 0<=eta<L;C['boundary_nonvanishing']+=1
     for j in range(8):
      for k in range(8-j):
       # -G'/G coefficients are sum y^(j+1); deflated difference directly
       D=lambda ys:sum(y**(j+1)*(1-y)**k for y in ys[removed:])
       assert abs(D(z)-D(zh))<=E*r**(-j)*(1+1/r)**k
       C['correlated_difference_enclosure']+=1
       dm=[sum(y**(j+i+1) for y in z[removed:])-sum(y**(j+i+1) for y in zh[removed:]) for i in range(k+1)]
       assert sum((-1)**i*comb(k,i)*v for i,v in enumerate(dm))==D(z)-D(zh)
       C['difference_identity']+=1
 print(json.dumps(dict(classification='SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION',fixtures=fixtures,counts=C,passed=sum(C.values())),indent=2))
if __name__=='__main__':main()
