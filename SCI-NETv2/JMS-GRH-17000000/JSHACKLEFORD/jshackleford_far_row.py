"""JS-FRP exact constant and synthetic geometry checks; not an RH proof."""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import json
C=22500; H=3*10**12; J=26*10**9; counts=Counter()
# Published N(t) estimate implies |N(t)-M(t)| <= log(t)+11 for t>=e.
assert Q(1038,10000)+Q(2573,10000)<1
assert Q(93675,10000)+Q(7,8)<11
assert 3**7<2400 and Q(8,3)**2>Q(44,7) and 2*Q(22,7)<8
assert Q(7,8)-Q(3,7)>Q(2,5) and 3*7+34<8*7 and Q(2400,20)>8
# These comparisons justify N(T/8)<N(2T)-N(T) for T>=2400.
assert 1032**2 < 150**2*48
# With e>2, 2*(512*exp(-14))**n < 1 for every n>=1.
assert Q(2*512,2**14)<1
assert Q(1,2)<1 and 64>4
# Low-k complementary range: n=j+1, k<max(48*n^3,256*n).
phase=Q(J,H)+Q(2*C*max(48*J**3,256*J),H**3)
assert phase<Q(3,2)
for g in map(Q,[150,151,200,299,300,500,1000,2400,10**6,3*10**12]):
 for d in (Q(-1,2),Q(-1,3),Q(-1,10),Q(0),Q(1,10),Q(1,3),Q(1,2)):
  A=g*g+Q(1,4)-d*d; B=2*d*g; den=A*A+B*B
  re=C*A/den; im=C*B/den; mag2=re*re+im*im; diff2=(1-re)**2+im**2
  assert g*g<=A and g**4<=den<=2*g**4;counts['denominator_geometry']+=1
  assert (Q(C)/(2*g*g))**2<=mag2<=(Q(C)/(g*g))**2;counts['node_size']+=1
  assert diff2<=1-Q(C)/(2*g*g);counts['contraction_squared']+=1
  assert abs(im)<=Q(C)/g**3 and abs(B)/A<=1/g;counts['phase_geometry']+=1
  if g>=300:
   assert 1-re>=Q(3,4) and abs(im)/(1-re)<=2*Q(C)/g**3;counts['difference_phase']+=1
for n in list(range(1,101))+[1000,10**6,10**9,J]:
 for factor in (1,2,10):
  k=factor*max(48*n**3,256*n);T2=Q(C*k,n)
  assert T2>=2400**2 and T2>(1032*n)**2;counts['far_row_threshold']+=1
  assert Q(n,k)<=Q(1,2);counts['witness_log_inequality']+=1
  assert 2*Q(1,32)**min(n,100)<1;counts['low_height_ratio_bound']+=1
  if n<=J:
   k0=max(48*n**3,256*n)-1
   assert Q(n,H)+Q(2*C*k0,H**3)<=phase<Q(3,2);counts['full_row_phase_bound']+=1
out=dict(classification='ANALYTIC_DERIVATION_WITH_PUBLISHED_ZERO_COUNT_AND_HEIGHT_PREMISES_NOT_RH_PROOF',far_k='max(48*(j+1)^3,256*(j+1))',full_rows=J,maximum_j=J-1,height=H,phase_upper=str(phase),phase_upper_approx=float(phase),counts=dict(counts),sample_checks=sum(counts.values()),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
R=Path(__file__).resolve().parent.parent;(R/'evidence/far_row_certificate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
