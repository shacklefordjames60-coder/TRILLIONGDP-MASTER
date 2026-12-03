"""Centered entire-function series with analytic Cauchy tail. Conditional on kernel and moment enclosures."""
from fractions import Fraction as Q
from math import factorial,comb
from dyadic import I
from herglotz import ld
import json,sys

def c(a=0,b=0): return I(a),I(b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sc(a,s):return a[0]*s,a[1]*s
def sq(a):return I.rounded(0 if a.lo<=0<=a.hi else min(a.lo*a.lo,a.hi*a.hi),max(a.lo*a.lo,a.hi*a.hi))
def div(a,b):
 d=sq(b[0])+sq(b[1]);
 if d.lo<=0:raise ValueError('complex denominator not separated from zero')
 t=mul(a,(b[0],-b[1]));return t[0]/d,t[1]/d

def ip(k):return (c(1),c(0,1),c(-1),c(0,-1))[k%4]
def overlap(a,b):return all(x.overlap(y) for x,y in zip(a,b))
def enc(a):return [x.enc() for x in a]
def bound(L):
 return min(Q(8*factorial(4*j))*Q(2,j*j)**(L+1)/(1-Q(2,j*j)) for j in range(2,31))
def tight_bound(M,L,j):
 # t<=7: dominate the first omitted monomial by the last known even moment.
 # For t>=7, the Cauchy circle |u-i|=1 is contained in |u|<=2.
 # Normalized full absolute tail integral is bounded by 2^-890.
 if not 0<=j<=L+1 or M<=0:raise ValueError('tail scope')
 first=M*16**(L+1)*49*Q(comb(L+1,j),factorial(2*L+2))
 ratio=Q(16*49,(2*L+4)*(2*L+3))*Q(L+2,L+2-j)
 if ratio>=1:raise ValueError('tail ratio')
 return first/(1-ratio)+Q(1,2**890)

def compute(data,nmax=15):
 m=[I(*p) for p in data['moments']]; L=len(m)-1
 if data['moment_orders']!=list(range(0,2*L+1,2)) or m[0].lo<=Q(1,4) or nmax+1>L:raise ValueError('scope or normalization')
 a=[I(1)]+[m[j]*Q((-16)**j,factorial(2*j))/m[0] for j in range(1,L+1)]
 E=bound(L); q=[]; tails=[]
 for j in range(nmax+2):
  v=c()
  for l in range(j,L+1):v=add(v,sc(ip(l-j),a[l]*comb(l,j)))
  e=min(E,tight_bound(m[-1].hi/m[0].lo,L,j)); tails.append(str(e)); q.append(add(v,(I(-e,e),I(-e,e))))
 # H=-g'/g, F=i*g'/g. Coefficients in u-i.
 d=[]
 for j in range(nmax+1):
  v=sc(q[j+1],j+1)
  for l in range(1,j+1):v=add(v,neg(mul(q[l],d[j-l])))
  d.append(div(v,q[0]))
 b=[]
 for n in range(nmax+1):
  v=mul(ip(1),d[0]) if not n else c()
  for j in range(1,n+1):v=add(v,sc(mul(ip(j+1),d[j]),2**j*comb(n-1,j-1)))
  b.append((v[0],I(0)) if not n else sc(v,Q(1,2)))
 mats=[] # independent congruence checker below
 return {'moment_degree':L,'centered_tail_bounds':tails,'cauchy_tail':str(E),'cauchy_tail_display':float(E),'g_at_i':enc(q[0]),'coefficients':[{'n':n,'real':v[0].enc(),'imag':v[1].enc(),'widths':[float(x.hi-x.lo) for x in v]} for n,v in enumerate(b)],'matrices':mats,'passes':sum(x['conditional_pass'] for x in mats),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(compute(json.load(open(sys.argv[1])),int(sys.argv[2])),indent=2))
