"""Exact rational constant/synthetic checks for JS-QSC-001; not zero evaluations."""
from fractions import Fraction as Q
from collections import Counter
from math import isqrt
from pathlib import Path
import json
C=22500; H=3*10**12; S=396*10**18; J=25*S-1; m0=1000; n0=m0*m0
# Counting estimates, phase, witness, and tail domination constants.
assert Q(11,4)**10<30000
assert Q(1038+2573,10000)+Q(93675,10000)/10<Q(13,10)
assert Q(13,10)*Q(21,10)<3
assert Q(1038+2573,10000)<1 and Q(93675,10000)<11
assert 30*(Q(4,35)-Q(1,100))>3
assert 2+Q(6,30)<3
assert Q(1,36)>Q(4,C)
assert Q(20)*(2+Q(20,m0))/(1-Q(20,m0))**3<44
assert 50*Q(50,49)**5<56
phase=Q((m0+1)**2,30*m0)*(Q(44,m0)+Q(56,m0*m0))
assert phase<Q(3,2)
x=Q(3,2);assert 1-x*x/2+x**4/24-x**6/720>Q(1,16)
assert Q(25)/(1-Q(25,n0))<26
assert 4*Q(m0+1,m0)**4<5
assert Q(1,C)<1-Q(1,2) # 2u<=1/2 in the saddle band
assert Q(9,32)>Q(1,4) and Q(9,8)>1
assert Q(4,3)**8>8 and Q(4,3)>Q(9,8)
assert Q(12)/(1-Q(1,4))==16
# Both extreme tails use m*(3/4)^n <= (3/4)^(n/2).
# Near shells use sum_{l>=20} exp(-l*l/4) < 2 exp(-100).
ratio=16*3**33*(Q(1200,2**100)+1700*Q(3,4)**1000)
assert ratio<1
assert J==9899999999999999999999
assert (J)**2<=25*(S*(J-1)+1)
counts=Counter()
for g in map(Q,[150,151,300,1200,29400,30000,100000,10**6,H,10*H]):
 for delta in (Q(-1,2),Q(-1,3),Q(-1,10),Q(0),Q(1,10),Q(1,3),Q(1,2)):
  A=g*g+Q(1,4)-delta*delta;B=2*delta*g;den=A*A+B*B;u=C/g**2;x=C*A/den;y=C*B/den
  assert g**4<=den<=g**4+2*g*g;counts['denominator']+=1
  assert x>=u*(1-2/g**2) and x*x+y*y<=u*u;counts['magnitude']+=1
  assert (1-x)**2+y*y<=(1-u)**2+4*u*u/C;counts['contraction']+=1
  if g>=29400:
   assert 0<x<Q(1,2) and (1-2*u)*u<=x/(1-x);counts['phase_lower']+=1
   assert x/(1-x)*(1+1/g**2)<=(1+2*u)*u;counts['phase_upper']+=1
for i in range(1501):
 t=Q(1,2)+Q(i,1000);v=1/t**2
 gap=(v-1)**2/(2*max(1,v))
 assert gap>=(t-1)**2/4;counts['annular_loss']+=1
for n in list(range(10**6,10**6+257))+[10**8,10**12,10**18,J]:
 m=isqrt(n);assert m*m<=n<(m+1)**2 and m>=m0
 assert Q((m+1)**2,30*m)*(Q(44,m)+Q(56,m*m))<Q(3,2);counts['phase_threshold']+=1
 assert Q(25)/(1-Q(25,n))<26 and 4*Q(m+1,m)**4<5;counts['witness_loss']+=1
 assert 30*(Q(4,35)-Q(1,100))>3;counts['count_threshold']+=1
for j in [2*10**6,2*10**6+1,10**9,10**12,10**18,J-2,J-1]:
 assert (j+1)**2<=25*(S*j+1);counts['integer_row_overlap']+=1
out=dict(classification='ANALYTICAL_DERIVATION_WITH_PUBLISHED_COUNT_AND_INHERITED_WEDGE_NOT_RH_PROOF',far_threshold='25*k >= (j+1)^2, j+1 >= 1000000',wedge_slope=S,full_rows=J,maximum_j=J-1,phase_upper=str(phase),phase_upper_approx=float(phase),tail_ratio_upper_approx=float(ratio),checks=dict(counts),sample_checks=sum(counts.values()),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
p=Path(__file__).resolve().parent.parent/'evidence/quadratic_saddle.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
