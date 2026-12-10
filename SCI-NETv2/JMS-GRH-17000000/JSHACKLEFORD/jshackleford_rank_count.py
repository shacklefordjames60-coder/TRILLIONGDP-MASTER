"""JS-RCC synthetic exact rational rank/count certificate; no actual Xi zeros."""
from fractions import Fraction as Q
from math import comb,ceil,floor
from collections import Counter
import json

def count_interval(mu,eps,a,B):
    if not (0<a<=B and eps>=0 and mu):raise ValueError('invalid support or error')
    N=len(mu); c=[Q((-1)**k*comb(N,k+1))/B**(k+1) for k in range(N)]
    v=sum(x*y for x,y in zip(c,mu)); E=eps*sum(map(abs,c)); q=1-a/B
    return max(Q(0),v-E),(v+E)/(1-q**N)

def H(mu,r):return [[mu[i+j] for j in range(r)] for i in range(r)]
def pd(A):
    A=[row[:] for row in A]; n=len(A)
    for i in range(n):
        p=A[i][i]
        if p<=0:return False
        for j in range(i+1,n):
            for k in range(i+1,n):A[j][k]-=A[j][i]*A[i][k]/p
    return True

def shift(A,t):return [[v-(t if i==j else 0) for j,v in enumerate(row)] for i,row in enumerate(A)]
def rank_bounds(mu,eps,a,B,s,rmax):
    if not (0<a<=B and s>0 and eps>=0 and rmax>=1 and len(mu)>=2*rmax-1):raise ValueError('invalid rank inputs')
    lower=0; upper=None
    for r in range(1,rmax+1):
        E=r*eps; L=a*s**(2*(r-1))/(r*(1+B)**(2*(r-1)))
        M=H(mu,r)
        if pd(shift(M,E)):lower=max(lower,r)
        # Strict negative eigenvalue of M-(L-E)I suffices; use stronger PD of (L-E)I-M only on a witness direction? 
        # A nonpositive pivot only proves lambda_min <= threshold; enforce strict slack by using L/2 instead.
        if E<L/4 and not pd(shift(M,L/2)):
            upper=r-1 if upper is None else min(upper,r-1)
    return lower,upper

def main():
    C=Counter(); O=Counter()
    for B in map(Q,['1/10','1','10']):
      for d in range(0,5):
       for sep in map(Q,['1/8','1/32','1/128']):
        a=B/2;s=B*sep; z=[a+i*s for i in range(d)];m=[1+(i+d)%3 for i in range(d)]; total=sum(m)
        N=16; rmax=5
        true=[sum(n*v**(k+1) for n,v in zip(m,z)) for k in range(N)]
        Lmin=min(a*s**(2*(r-1))/(r*(1+B)**(2*(r-1))) for r in range(1,rmax+1))
        for mode in ('exact','tight','loose'):
          eps=Q(0) if mode=='exact' else min(Lmin/1000,B**N/10**45) if mode=='tight' else 2*B
          mu=[v+eps*Q((-1)**k,2) for k,v in enumerate(true)]
          lo,hi=count_interval(mu,eps,a,B); assert lo<=total<=hi; C['count_enclosure']+=1
          first=max(0,ceil(lo));last=floor(hi);assert first<=total<=last;C['integer_enclosure']+=1
          if first==last:assert first==total;O[mode+'_count_unique']+=1
          else:O[mode+'_count_abstain']+=1
          l,u=rank_bounds(mu,eps,a,B,s,rmax);assert l<=d and (u is None or d<=u);C['rank_enclosure']+=1
          if u==l:assert l==d;O[mode+'_rank_unique']+=1
          else:O[mode+'_rank_abstain']+=1
          if mode!='loose':assert first==last==total and l==u==d;C['tight_joint_recovery']+=1
    # Exact reciprocal remainder and rank lower bound on fixture supports.
    for B in map(Q,['1/10','1','10']):
      for j in range(1,21):
       z=B*Q(j,20)
       for N in range(1,13):
        P=sum((Q((-1)**k*comb(N,k+1))/B**(k+1))*z**k for k in range(N))
        assert z*P==1-(1-z/B)**N;C['reciprocal_identity']+=1
    print(json.dumps(dict(classification='SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION',checks=C,outcomes=O,passed=sum(C.values()),fixtures=135),indent=2))
if __name__=='__main__':main()
