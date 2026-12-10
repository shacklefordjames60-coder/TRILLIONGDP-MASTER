"""Exact rational checks for JS-SPC and JS-AWO; not new zeta-zero evaluations."""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import json
C=22500; H=3*10**12; q=Q(C,H*H); J=119*10**11
A=Q(101,100); Z=Q(1010001,1000000); S=Q(99,100)/q; eps=Q(1,100000)
# Global constants for the signed saddle phase bound.
assert Q(4,27)<Q(77,200)**2
assert Q(20,19)*(Q(20,19)**2-1)<Q(77,200)
assert eps*Q(20,19)**3<Q(1,1000)
assert Q(C,360000)==Q(1,16) and 4*Q(386,1000)<Q(31,20)
x=Q(31,20); assert 1-x*x/2+x**4/24-x**6/720>Q(1,100)
g=100000
assert 1-Q(2,g*g)>1-eps and (1+Q(1,g*g))/(1-Q(C,g*g))<1+eps
assert Q(19,20)*250000>g and Q(360000,10**12)<Q(1,10**6)
# Contraction from denominator geometry and the alternating exp series.
assert Q(1,36)>Q(4,C)
# Inherited witness band estimates: log v-v <= -1-.005 for v>=400/361.
v=Q(400,361); assert (v-1)**2/(2*v)>Q(5,1000)
v=Q(10000,10201); assert (1-v)**2/v+Q(2,10**6)+Q(1,999999)<Q(1,1000)
assert Q(250000)*(Q(1,1400)-Q(1,2000))>6
assert 200000<2**4000
# Real witness interval at height H, with exact transformed endpoints.
glo=Q(9950370,10**7)*H; ghi=Q(9950371,10**7)*H
assert ghi-glo==300000 and glo>24 and ghi<H<2**42
assert (ghi-glo)/7>2*42+22
assert A<=H*H/(ghi*ghi+Q(1,4))<=H*H/(glo*glo+Q(1,4))<=Z
c=A*q/11250
assert 1/c<2**83
assert Q(4*7,150)<1  # total absolute tail weight < 1 via N(t)<=t log t
assert Q(1,100)-Q(1,2)*Q(1,100)**2==Q(199,20000)
assert Z/(1-Z*q)-1<Q(10002,10**6)
loss=Q(199,20000)-Q(99,100)*Q(10002,10**6)
assert loss>Q(48,10**6) and 2*10**6*loss>83
assert S==396*10**18
assert Q(J*J,360000)*(1+Q(1,2*10**6))<S
# Verify rational geometry and phase ratio on synthetic nodes, not actual zeros.
cnt=Counter()
for g in map(Q,[150,151,300,1200,100000,237500,250000,10**6,H,10*H]):
 for d in (Q(-1,2),Q(-1,3),Q(-1,10),Q(0),Q(1,10),Q(1,3),Q(1,2)):
  a=g*g+Q(1,4)-d*d; b=2*d*g; den=a*a+b*b; u=C/(g*g); x=C*a/den; y=C*b/den
  assert g**4<=den<=g**4+2*g*g;cnt['denominator']+=1
  assert (1-x)**2+y*y<=(1-u)**2+4*u*u/C;cnt['contraction_geometry']+=1
  assert abs(b)/a<=1/g;cnt['phase_geometry']+=1
  if g>=100000:
   assert 0<x< Q(1,2);cnt['phase_ratio_domain']+=1
   assert (1-eps)*u<=x/(1-x);cnt['phase_ratio_lower']+=1
   assert x/(1-x)*(1+1/g**2)<(1+eps)*u;cnt['phase_ratio_upper']+=1
for i in range(401):
 z=Q(i,380)
 assert z*abs(1-z*z)<=Q(77,200);cnt['saddle_kernel']+=1
 assert z*abs(1-z*z)+eps*z**3<Q(386,1000);cnt['saddle_phase']+=1
for j in [2*10**6,2*10**6+1,10**9,10**12,39*10**11,10**13,J-1]:
 n=j+1; assert Q(n**3,360000)<=S*j;cnt['row_overlap']+=1
 for v in (Q(0),Q(1,4),Q(1,2),Q(99,100)):
  k=v*j/q
  assert Q(199,20000)*j-k*q*Q(10002,10**6)>=loss*j>83;cnt['witness_ratio']+=1
out=dict(classification='ANALYTIC_DERIVATION_WITH_PUBLISHED_THEOREMS_NOT_RH_PROOF',far_threshold='k >= (j+1)^3/360000, j+1>=1000000',wedge_slope=int(S),full_rows=J,max_j=J-1,witness_height_interval=[str(glo),str(ghi)],loss_lower=str(loss),sample_checks=sum(cnt.values()),checks=dict(cnt),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
p=Path(__file__).resolve().parent.parent/'evidence/saddle_overlap.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
