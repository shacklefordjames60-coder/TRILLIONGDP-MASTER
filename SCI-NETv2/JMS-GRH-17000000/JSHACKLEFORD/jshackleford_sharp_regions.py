"""Exact rational checks for JS-SFR/JS-HWW; synthetic geometry, not actual zero tests."""
from fractions import Fraction as Q
from math import factorial,ceil
from collections import Counter
from pathlib import Path
import json
C=22500; H=3*10**12; J=675*10**9; q=Q(C,H*H); A=Q(49,50); f=Q(33,32); c=3*q/11250; S=Counter()
# Global constants; each assertion is separate from the sample counts.
assert (1-A)**2>Q(4,C)
assert (1+Q(2,150**2))*Q(99,100)**2<1
assert Q(64,63)<f and Q(22500,210)>(2+8*f)**2
assert Q(256,255)<Q(101,100)
assert sum(Q(291,100)**i/factorial(i) for i in range(12))>Q(200,11)
assert Q(8,3)**8>2400 and Q(8,3)**6>150
assert Q(3,4)/7>Q(1,10) and 58<Q(2400,10) and Q(1,800)<Q(1,10)
# Count estimate <= log(t)+11 from published constants.
assert Q(1038+2573,10000)<1 and Q(93675,10000)<11
assert Q(1,6)+Q(12,150)<1 and Q(4*7,150)<1
# Phase below the far-row threshold, uniform over n<=J.
phase=Q(J,H)+f*C*max(Q(J**3,210),256*J)/H**3
assert phase==Q(425367,286720) and phase<Q(3,2)
# A real zero exists in (H/2,11H/20] by the published counting and height theorems.
assert Q(H,140)>2*42+22 and H<2**42 and H//2>21
assert (Q(11,20)*H)**2+Q(1,4)<Q(H*H,3)
assert 1/c<2**81 and q<Q(1,204) and Q(5,1)/(1-4*q)<Q(51,10)
assert Q(13,12)-Q(51,50)==Q(19,300) and Q(19*2048,300)>81
assert 1/(5*q)==8*10**19 and 2048<J
for g in map(Q,[150,151,160,200,300,600,1200,2400,10000,10**6,H]):
 for d in (Q(-1,2),Q(-1,3),Q(-1,10),Q(0),Q(1,10),Q(1,3),Q(1,2)):
  a=g*g+Q(1,4)-d*d;b=2*d*g;den=a*a+b*b;u=C/(g*g)
  re=C*a/den;im=C*b/den;mag2=re*re+im*im;diff2=(1-re)**2+im*im
  assert g**4<=den<=g**4+2*g*g;S['denominator']+=1
  assert (Q(99,100)*u)**2<=mag2<=u*u;S['magnitude']+=1
  assert re>=u*(1-2/g**2);S['real_part']+=1
  assert diff2<=(1-u)**2+Q(4,C)*u*u<=(1-A*u)**2;S['contraction']+=1
  assert abs(im)<=C/g**3 and abs(b)/a<=1/g;S['node_phase']+=1
  if g>=1200:
   assert 1-re>=1-Q(1,64) and abs(im)/(1-re)<=f*C/g**3;S['difference_phase']+=1
for n in list(range(1,129))+[1000,10**6,10**9,J]:
 for m in (1,2,5):
  k=m*max(ceil(Q(n**3,210)),256*n);T2=Q(C*k,n)
  assert T2>=2400**2 and T2>((2+8*f)*n)**2;S['far_threshold']+=1
  assert Q(n,k)<=Q(1,256);S['witness_band']+=1
  k0=max(ceil(Q(n**3,210)),256*n)-1
  assert Q(n,H)+f*C*k0/H**3<=phase;S['full_row_phase']+=1
for g in (Q(H,2),Q(21*H,40),Q(11*H,20)):
 y=Q(C)/(g*g+Q(1,4)); assert 3*q<=y<=4*q;S['high_witness_geometry']+=1
for j in (2048,2049,10000,10**6,10**12,10**20):
 for factor in (0,Q(1,2),1):
  k=Q(factor)*j/(5*q)
  assert -Q(13,12)*j+Q(51,10)*q*k<=-Q(19,300)*j;S['wedge_exponent']+=1
out=dict(classification='ANALYTICAL_DERIVATION_WITH_PUBLISHED_THEOREMS_NOT_RH_PROOF',far_k='max(ceil((j+1)^3/210),256*(j+1))',full_rows=J,maximum_j=J-1,phase_upper=str(phase),wedge_slope=8*10**19,wedge_large_j=2048,counts=dict(S),sample_checks=sum(S.values()),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://arxiv.org/abs/2004.09765')
R=Path(__file__).resolve().parent.parent;(R/'evidence/sharp_regions.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
