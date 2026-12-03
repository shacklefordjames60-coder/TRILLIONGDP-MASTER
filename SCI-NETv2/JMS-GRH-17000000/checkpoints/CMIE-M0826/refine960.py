"""Residual moment compression after removing 22 inherited isolated real nodes.
Root proposals are approximate; acceptance is interval endpoint sign reversal.
All numerical conclusions are conditional on inherited complete contour and kernel bounds.
"""
from fractions import Fraction as Q
from mpmath import mp,iv
from fresh import exact, enc, positive
from dyadic import I
import json,sys

def qiv(x):
 x=Q(x);return iv.mpf(x.numerator)/x.denominator

def refine(parent):
 iv.dps=420;mp.dps=390;step=512;cutoff=8;terms=1000;bits=960;T=32
 c=2*iv.pi/iv.sqrt(23);h=iv.mpf(1)/step;a=iv.mpf(1)/2;nodes=[]
 for j in range(step*cutoff+1):
  u=h*j;q=iv.exp(-c*iv.exp(u));q23=q**23;p=iv.mpf(1);v=w=iv.mpf(1)
  n=max(12,terms//(2**(j//step)))
  for _ in range(n):v*=q;w*=q23;p*=(1-v)*(1-w)
  err=q**(n+1)/(1-q)+q23**(n+1)/(1-q23)
  if not positive(1-err):raise ValueError('product tail')
  w=2*iv.exp(u/2)*q*p*iv.mpf([(1-err).a,1])*h
  if j==0:w/=2
  nodes.append((u,w))
 b=c*iv.cos(a);B=2*iv.exp(T*a)*iv.exp(-b)/(b*(1-iv.exp(-b))**2)
 E=(2*B/(iv.exp(2*iv.pi*a/h)-1)+2*iv.exp(cutoff-c*iv.exp(cutoff))/(c*iv.exp(cutoff)-1)).b
 mid=[(mp.mpf(j)/step, (mp.mpf(w._mpi_[0])+mp.mpf(w._mpi_[1]))/2) for j,(u,w) in enumerate(nodes)]
 def f(t):return mp.fsum(w*mp.cos(t*u) for u,w in mid)
 def eval_iv(t):
  v=sum((w*iv.cos(qiv(t)*u) for u,w in nodes),iv.mpf(0))+iv.mpf([-E,E]);l,r=map(exact,v._mpi_);return (1 if l>0 else -1 if r<0 else 0,enc(v))
 rows=[]
 for row in parent['rows']:
  a,b=Q(row['lower']),Q(row['upper']);l=mp.mpf(a.numerator)/a.denominator;r=mp.mpf(b.numerator)/b.denominator
  z=(l+r)/2; z-=f(z)/(-mp.fsum(w*u*mp.sin(z*u) for u,w in mid));n=int(mp.floor(z*2**bits));lo,hi=Q(n-1,2**bits),Q(n+2,2**bits)
  s,t=eval_iv(lo),eval_iv(hi)
  if not a<lo<hi<b or s[0]*t[0]!=-1 or [s[0],t[0]]!=row['signs']:raise ValueError('refinement failed '+str(row['index']))
  rows.append({'index':row['index'],'lower':str(lo),'upper':str(hi),'signs':[s[0],t[0]],'enclosures':[s[1],t[1]]})
  print('refined',row['index'],file=sys.stderr,flush=True)
 return {'height':T,'rows':rows,'bits':bits,'dps':420,'step':step,'cutoff':cutoff,'terms':terms,'analytic_error':enc(E),'classification':'CONDITIONAL_REFINEMENT_NOT_NEW_CONTOUR'}

def residual(data,brackets,count=60):
 if data['scale']!=32 or len(brackets['rows'])!=22 or brackets['height']!=32:raise ValueError('scope')
 # scale y=64x. Total mass is still x, not y.
 roots=[]
 for row in brackets['rows']:
  l,u=Q(row['lower']),Q(row['upper']);sg=[]
  for a,b in row['enclosures']:
   a,b=Q(a),Q(b);sg.append(1 if a>0 else -1 if b<0 else 0)
  if not 0<l<u<32 or sg!=row['signs'] or sg[0]*sg[1]!=-1:raise ValueError('root scope')
  roots.append(I.rounded(16/u**2,16/l**2))
 out=[];v=roots[:]
 for k,(a,b) in enumerate(data['scaled_power_sums'][:count]):
  h=I.rounded(Q(a)*2**(5*k-1) if k else Q(a)/2,Q(b)*2**(5*k-1) if k else Q(b)/2)
  h=h-sum(v,I(0));out.append(h.enc());v=[p*x*64 for p,x in zip(v,roots)]
 return {'moments':out,'scale':'y=64x, weight x','known_removed':22,'conditional':True}
if __name__=='__main__':
 if sys.argv[1]=='refine':out=refine(json.load(open('parent-brackets.json')))
 else:out=residual(json.load(open(sys.argv[2])),json.load(open(sys.argv[3])),int(sys.argv[4]))
 print(json.dumps(out,indent=2))
