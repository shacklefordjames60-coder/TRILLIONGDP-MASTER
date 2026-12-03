"""Separate coefficient-series quadrature, selected moment orders. Shared mpmath.iv."""
from mpmath import iv
from fractions import Fraction as Q
from math import factorial
from fresh import exact,enc,positive
import json

def coeff(N):
 a=[0]*(N+1);a[1]=1
 for step in (1,23):
  for j in range(step,N,step):
   for k in range(N,j,-1):a[k]-=a[k-j]
 return a

def run(parent):
 iv.dps=110;step=128;cutoff=7;N=240;orders=[0,2,40,80,120,160,200,240]
 c=2*iv.pi/iv.sqrt(23);a=iv.mpf(1)/2;b=c*iv.cos(a);h=iv.mpf(1)/step;L=iv.exp(cutoff);A=coeff(N);totals=[iv.mpf(0) for k in orders]
 for j in range(step*cutoff+1):
  u=h*j;q=iv.exp(-c*iv.exp(u));v=iv.mpf(0)
  for k in reversed(A):v=v*q+k
  err=(q**(N+1)*(N+1-N*q)/(1-q)**2).b
  w=2*iv.exp(u/2)*(v+iv.mpf([-err,err]))*h
  if j==0:w/=2
  for i,k in enumerate(orders):totals[i]+=w*u**k if k else w
 rows=[]
 for k,v in zip(orders,totals):
  integ=iv.exp(-b)*sum((iv.mpf(factorial(k)//factorial(l))/b**(k-l+1) for l in range(k+1)),iv.mpf(0))
  B=2*(1+a)**k*integ/(1-iv.exp(-b))**2;disc=2*B/(iv.exp(2*iv.pi*a/h)-1)
  rate=c*L-1-iv.mpf(k)/cutoff
  if not positive(rate):raise ValueError('tail monotonicity')
  tail=2*cutoff**k*iv.exp(cutoff-c*L)/rate;err=(disc+tail).b
  cur=enc(v+iv.mpf([-err,err]));old=parent['moments'][k//2];lo,hi=map(Q,cur);a0,b0=map(Q,old)
  rows.append({'order':k,'enclosure':cur,'overlap':max(lo,a0)<=min(hi,b0),'relative_width_display':float((hi-lo)/((hi+lo)/2))})
 return {'dps':110,'coefficient_count':N,'step_denominator':step,'cutoff':cutoff,'rows':rows,'matches':sum(x['overlap'] for x in rows),'classification':'ALTERNATIVE_REPRESENTATION_SHARED_BACKEND','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('fresh-spectral.json'))),indent=2))
