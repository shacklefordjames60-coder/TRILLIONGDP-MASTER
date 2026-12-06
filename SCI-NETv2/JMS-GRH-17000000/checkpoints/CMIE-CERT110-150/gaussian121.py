"""Rational upper bound for fourth log-kernel derivative on x=c exp(u) in [1.3,3.6].
All comparisons exact; analytic use conditional on even modular kernel identity.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
S=10**35

def down(a):return a.numerator*S//a.denominator

def up(a):return -((-a.numerator*S)//a.denominator)

def interval(a,b=None):return down(Q(a)),up(Q(a if b is None else b))
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def mul(a,b):
 v=[x*y for x in a for y in b];return min(v)//S,-(-max(v)//S)
def expneg(x):
 # exp(x) positive Taylor partial sum + geometric remainder. x <= 18/5, N=60.
 assert 0<=x<=Q(18,5)
 term=Q(1);p=term
 for k in range(1,61):term*=x/k;p+=term
 tail=term*x/61/(1-x/62)
 return Q(1,p+tail),Q(1,p)
def poly(y):
 # y^4-6y^3+7y^2-y, exact interval Horner
 p=interval(1)
 for c in (-6,7,-1,0):p=plus(mul(p,y),interval(c))
 return p

def upper(a,b,N=24):
 q=interval(expneg(b)[0],expneg(a)[1]); qn=interval(1); total=neg(interval(a,b))
 for n in range(1,N+1):
  qn=mul(qn,q);sig=sum((Q(1,d) for d in range(1,n+1) if n%d==0),Q(0));term=mul(mul(poly(interval(n*a,n*b)),qn),interval(sig));total=plus(total,neg(term))
 # Omitting all n>N and the entire 23-product is safe: P4(y)>0 for y>=6.
 assert (N+1)*a>=6 and 23*a>=6
 return total[1]

def main():
 for G in (100,200,500,1000):
  values=[upper(Q(j,G),Q(j+1,G)) for j in range(13*G//10,36*G//10)]
  worst=max(values);print(G,len(values),str(Q(worst,S)),float(Q(worst,S)),flush=True)
  if worst<0:
   data={'interval':['13/10','18/5'],'grid':G,'intervals':len(values),'truncation':24,'fixed_point_scale':str(S),'max_fourth_derivative_upper':str(Q(worst,S)),'status':'PASS_EXACT','omitted_terms_nonpositive':True}
   Path(__file__).with_name('gaussian121.json').write_text(json.dumps(data,indent=2)+'\n');return
 raise ValueError('inconclusive')
if __name__=='__main__':main()
