"""Independent coefficient-series interval endpoint refinement, conditional on kernel bounds."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
from mpmath import mp,iv
from refine import exact,enc
from zero_replay import coeff,qiv

def refine_roots(start=64,end=80,first_index=60,bits=320,step=160,cutoff=6,terms=400,dps=220):
 iv.dps=dps;mp.dps=dps-15
 c=2*iv.pi/iv.sqrt(23);h=iv.mpf(1)/step; a=iv.mpf(1)/2; nodes=[]
 A=[(j,k) for j,k in enumerate(coeff(terms)) if k]
 for j in range(step*cutoff+1):
  u=h*j;q=iv.exp(-c*iv.exp(u));v=iv.mpf(0);last=terms
  for k,b in reversed(A):v=v*q**(last-k)+b;last=k
  v*=q**last
  e=(q**(terms+1)*(terms+1-terms*q)/(1-q)**2).b
  w=2*iv.exp(u/2)*(v+iv.mpf([-e,e]))*h
  if j==0:w/=2
  nodes.append((u,w))
 b=c*iv.cos(a);B=2*iv.exp(end*a)*iv.exp(-b)/(b*(1-iv.exp(-b))**2)
 E=(2*B/(iv.exp(2*iv.pi*a/h)-1)+2*iv.exp(-c*iv.exp(cutoff))/c).b
 mid=[(mp.mpf(j)/step,(mp.mpf(w._mpi_[0])+mp.mpf(w._mpi_[1]))/2) for j,(_,w) in enumerate(nodes)]
 def f(t):return mp.fsum(w*mp.cos(t*u) for u,w in mid)
 def df(t):return -mp.fsum(w*u*mp.sin(t*u) for u,w in mid)
 def eval_iv(t):
  v=sum((w*iv.cos(qiv(t)*u) for u,w in nodes),iv.mpf(0))+iv.mpf([-E,E]);l,r=map(exact,v._mpi_);return (1 if l>0 else -1 if r<0 else 0,enc(v))
 parents=[]
 for path in (f'slab-{a}-{a+2}.json' if a>=72 else f'slab-{a}-{a+4}.json' for a in range(start,end,2) if a>=72 or a%4==0):
  for l,u in json.loads(Path(path).read_text())['brackets']:
   parents.append(dict(index=first_index+len(parents),lower=l['t'],upper=u['t'],signs=[l['sign'],u['sign']]))
 rows=json.loads(Path(f'refined-progress-{start}-{end}.json').read_text()) if Path(f'refined-progress-{start}-{end}.json').exists() else []
 for row in parents[len(rows):]:
  l,r=Q(row['lower']),Q(row['upper']);qmp=lambda z:mp.mpf(z.numerator)/z.denominator
  z=(qmp(l)+qmp(r))/2
  for _ in range(8):
   delta=f(z)/df(z);z-=delta
   if abs(delta)<mp.mpf(2)**(-bits-12):break
  j=int(mp.floor(z*2**bits));lo,hi=Q(j-1,2**bits),Q(j+2,2**bits)
  s,t=eval_iv(lo),eval_iv(hi)
  if not l<lo<hi<r or [s[0],t[0]]!=row['signs'] or s[0]*t[0]!=-1:raise ValueError(('refinement failed',row['index'],s[0],t[0]))
  rows.append(dict(index=row['index'],lower=str(lo),upper=str(hi),signs=[s[0],t[0]],enclosures=[s[1],t[1]],parent=[str(l),str(r)]))
  print('refined',row['index'],flush=True)
  Path(f'refined-progress-{start}-{end}.json').write_text(json.dumps(rows))
 out=dict(height=end,start=start,bits=bits,step=step,cutoff=cutoff,terms=terms,dps=dps,analytic_error=enc(E),rows=rows,conditional=True)
 Path(f'refined-{start}-{end}.json').write_text(json.dumps(out,indent=2));return out
if __name__=='__main__':refine_roots(*map(int,sys.argv[1:]))
