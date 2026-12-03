"""Outward integer cosine evaluation of the 106-node residual; no global claim."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
from math import comb
from residual100 import S,outward,load
C=Q(32,39999); BETA=Q(1,5000); MASS=Q(34,125)

def add(a,b):return a[0]+b[0],a[1]+b[1]
def rat(a,c):
 c=Q(c);lo,hi=a if c>=0 else a[::-1];return lo*c.numerator//c.denominator,-(-hi*c.numerator//c.denominator)
def mul(a,b):
 v=[x*y for x in a for y in b];return min(v)//S,-(-max(v)//S)
def shift(h):
 p=[rat(a,Q(39999,20000)**k) for k,a in enumerate(h)];out=[]
 for j in range(len(h)):
  v=(0,0)
  for k in range(j+1):v=add(v,rat(p[k],(-1)**(j-k)*comb(j,k)))
  out.append(v)
 return out

def init(z):
 a=b=(0,0);t=u=(S,S);K=256
 for k in range(K):
  a=add(a,t);b=add(b,u);t=rat(t,-z/((2*k+1)*(2*k+2)));u=rat(u,-z/((2*k+2)*(2*k+3)))
 if z>=(2*K+1)*(2*K+2):raise ValueError('alternating tail')
 return add(a,(min(0,t[0]),max(0,t[1]))),rat(add(b,(min(0,u[0]),max(0,u[1]))),-z/2)

def evaluate(s,m):
 z=C*s*s;a,b=init(z);v=(0,0);best=None;e=MASS*3**(BETA*s).__ceil__()
 for j in range(len(m)):
  v=add(v,mul(a,m[j]));n=j+1;e*=z/((2*n-1)*(2*n));ei=(e*S).__ceil__();box=(v[0]-ei,v[1]+ei)
  if best is None or box[1]-box[0]<best[0][1]-best[0][0]:best=(box,n)
  a,b=b,rat(add(rat(b,-(4*j+2)*(j+1)),rat(a,-z)),Q(1,4*(j+2)*(j+1)))
 return best

def cosh_upper(q):
 q=Q(q);term=total=Q(1)
 for k in range(1,16):term*=q*q/((2*k-1)*2*k);total+=term
 ratio=q*q/(31*32)
 if ratio>=1:raise ValueError('cosh scope')
 return total+term*ratio/(1-ratio)
def run(data,limit=4000):
 h=[outward(Q(a),Q(b)) for a,b in data['moments']];mass=Q(data['mass_upper']);assert mass<MASS
 m=shift(h);r0=Q(h[0][0],S);abs2=Q(h[1][1],S*625)*Q(5000,4999)
 near0=(Q(h[1][0],S*625)>MASS/625*(cosh_upper(Q(1,8))-1) and r0>MASS*(cosh_upper(Q(1,8))-1))
 rows=[];end=2 if near0 else 0;minimum=None;prev=None
 for s in range(2,limit+1,2):
  (a,b),n=evaluate(s,m);bound=Q(max(abs(a),abs(b)),S);status='PASS' if bound<r0 else 'INCONCLUSIVE'
  margin=None
  if prev is not None:
   margin=r0-max(prev,bound)-abs2*cosh_upper(BETA*s)/2
   if end==s-2 and margin>0:end=s;minimum=margin if minimum is None else min(minimum,margin)
  rows.append(dict(s=s,N=n,interval=[str(Q(a,S)),str(Q(b,S))],status=status,margin=str(margin) if margin is not None else None))
  prev=bound
  if s%200==0:print(s,end,flush=True)
  if s>end+20:break
 return dict(continuous_limit=end,near_zero_pass=near0,minimum_margin=str(minimum),margin_display=float(minimum) if minimum is not None else None,absolute_second_moment_bound=str(abs2),rows=rows,sample_passes=sum(r['status']=='PASS' for r in rows),conditional=True)
if __name__=='__main__':
 d=run(load('residual100-results.json'));Path('cosine100-results.json').write_text(json.dumps(d,indent=2));print({k:v for k,v in d.items() if k!='rows'},flush=True)
