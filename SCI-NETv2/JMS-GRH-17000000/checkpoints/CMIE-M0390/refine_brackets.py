"""Fresh interval signs, with analytic strip and tail error as in zero_replay.py."""
from mpmath import iv
from fractions import Fraction as Q
from zero_replay import coeff,qiv
from refine import exact,enc
import json

def run(r,T=32):
 iv.dps=85;c=2*iv.pi/iv.sqrt(23);h=iv.mpf(1)/64;a=iv.mpf(1)/2;L=6;N=192;A=coeff(N);nodes=[]
 for j in range(64*L+1):
  u=h*j;q=iv.exp(-c*iv.exp(u));v=iv.mpf(0)
  for k in reversed(A):v=v*q+k
  e=(q**(N+1)*(N+1-N*q)/(1-q)**2).b
  w=2*iv.exp(u/2)*(v+iv.mpf([-e,e]))*h
  nodes.append((u,w/2 if j==0 else w))
 b=c*iv.cos(a);B=2*iv.exp(T*a)*iv.exp(-b)/(b*(1-iv.exp(-b))**2)
 E=(2*B/(iv.exp(2*iv.pi*a/h)-1)+2*iv.exp(L-c*iv.exp(L))/(c*iv.exp(L)-1)).b
 def s(t):
  v=sum((w*iv.cos(qiv(t)*u) for u,w in nodes),iv.mpf(0))+iv.mpf([-E,E]);lo,hi=map(exact,v._mpi_);return (1 if lo>0 else -1 if hi<0 else 0,[str(lo),str(hi)])
 rows=[]
 for k,(lo,hi) in enumerate(r['brackets'],1):
  l,u=Q(lo['t']),Q(hi['t']);a,b=s(l),s(u)
  if a[0]*b[0]!=-1:raise ValueError('initial signs not reproduced')
  for _ in range(26):
   m=(l+u)/2;v=s(m)
   if not v[0]:break
   if v[0]==a[0]:l,a=m,v
   else:u,b=m,v
  rows.append({'index':k,'lower':str(l),'upper':str(u),'lower_display':float(l),'upper_display':float(u),'signs':[a[0],b[0]],'enclosures':[a[1],b[1]]})
 return {'height':T,'rows':rows,'analytic_error':enc(E),'certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('contour-T32.json'))),indent=2))
