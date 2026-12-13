from pathlib import Path
from fractions import Fraction as F
from math import comb,ceil,factorial
import json,mpmath as mp
from mpmath import iv
P=Path(__file__).resolve().parent
mp.mp.dps=280
H=3000175332800;K=2**40; S=3100000000000
checks=0;out=[]
def ck(x):
 global checks
 assert x;checks+=1
def ends(v):return mp.mpf(v.a._mpi_[0]),mp.mpf(v.b._mpi_[1])
def rat(v):return iv.mpf(v.numerator)/v.denominator
def width(v):return max(ends(v.real)[1]-ends(v.real)[0],ends(v.imag)[1]-ends(v.imag)[0])
def weights(z,q):
 c=z/(1-z); C=c**q; D=(1-z)**(-q)
 l=[1-(-1)**q*C];r=[iv.mpc(0)]*q;r[-1]=-D*(-1)**q
 for k in range(1,q):l.append(z*l[-1]-C*(-1)**(q-k)*comb(q,k))
 for k in range(q-1,0,-1):r[k-1]=z*r[k]-D*(-1)**k*comb(q,k)
 return l,r

def run(n,L,t,q,ge,ae,direct,prec):
 iv.dps=prec;s=iv.mpc(iv.mpf(47)/50,t);z=iv.exp(-s/n);zL=iv.exp(-s*L/n);g=F(1,2**ge);a=F(2)**ae;r=F(L,n)
 ck(ends(abs(1-z))[0]>mp.mpf(g.numerator)/g.denominator);ck(n+L<=K or n>=K)
 def f(k):
  u=iv.mpf(k)/n;w=iv.mpf(1) if n<K else 2-iv.mpf(n+k)/K
  return w*iv.exp(s*(u-iv.ln(1+u)))
 left=[f(k) for k in range(q)];right=[f(L-1-k) for k in range(q)]
 l,rw=weights(z,q);scale=iv.exp(-s*iv.ln(n));v=scale*sum((l[k]*left[k]-zL*rw[k]*right[k] for k in range(q)),iv.mpc(0))
 # Archived triangular formula; right array in increasing index order.
 x=left[:];y=right[::-1];coef=1/(1-z);zp=zL;old=iv.mpc(0)
 for j in range(q):
  old+=coef*(x[0]-zp*y[-1]);coef*=z/(1-z);zp/=z
  x=[b-a for a,b in zip(x,x[1:])];y=[b-a for a,b in zip(y,y[1:])]
 old*=scale
 diff=v-old;ck(ends(diff.real)[0]<=0<=ends(diff.real)[1]);ck(ends(diff.imag)[0]<=0<=ends(diff.imag)[1])
 C=S*r*r*a*(1+a)/(1-r*(1+a));B=2*3**ceil(C);eps=iv.exp(-iv.mpf(47)/50*iv.ln(n))*L*rat(F(B*factorial(q),1)/(a*L*g)**q)
 if direct:
  ref=sum(((iv.mpf(1) if n<K else 2-iv.mpf(k)/K)*iv.exp(-s*iv.ln(k)) for k in range(n,n+L)),iv.mpc(0));ck(ends(abs(v-ref))[1]<=ends(eps)[0]);dd=mp.nstr(ends(abs(v-ref))[1],10)
 else:dd=None
 budget=mp.power(n,-mp.mpf('.94'))*L*mp.power(2,-56)
 qualifies=width(v)<budget
 if prec==260:ck(qualifies)
 row=dict(n=n,L=L,t=t,q=q,guard_exp=ge,radius_exp=ae,precision=prec,linear_width=mp.nstr(width(v),12),triangle_width=mp.nstr(width(old),12),direct_discrepancy=dd,comparison_upper=mp.nstr(ends(abs(diff))[1],12),remainder_lower=mp.nstr(ends(eps)[0],12),width_budget=mp.nstr(budget,12),width_qualifies=qualifies)
 out.append(row);print(row,flush=True)
# actual direct and production-sized comparisons
for n,L,q,ge,ae,t in [(2**30,2048,28,4,-1,H+6),(K,2048,28,4,3,H+6),(2*K-2048,2048,28,4,3,H+6)]:run(n,L,t,q,ge,ae,True,260)
for n,L,q,ge,ae,t in [(2**34,2**17,12,4,-4,H+6),(2**39,2**31,45,4,-20,H+6),(K,2**33,45,4,-22,2966914032520),(2*K-2**33,2**33,45,4,-22,3086654713530)]:run(n,L,t,q,ge,ae,False,260)
# Find a phase in (2*g,4*g) in j=36, aligned to the plan's block grid.
j=36;L=2**19;g=mp.mpf(1)/1024;t=H+6
found=None
for m in range(4,8):
 for offset in (mp.mpf('2.5')*g,mp.mpf('3.5')*g):
  n=int(mp.nint(t/(2*mp.pi*m+offset)/L))*L
  if 2**j<=n<2**(j+1):
   d=abs(t/mp.mpf(n)-2*mp.pi*m)
   if 2*g<d<4*g:found=n;break
 if found:break
ck(found is not None)
for prec in (100,180,190,200,220,260):run(found,L,t,58,10,-2,False,prec)
(P/'regressions.json').write_text(json.dumps(dict(checks=checks,rows=out,direct_terms=6144),indent=2)+'\n');print('PASS',checks)
