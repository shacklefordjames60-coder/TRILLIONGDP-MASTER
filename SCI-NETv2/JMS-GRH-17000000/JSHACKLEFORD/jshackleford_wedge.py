"""Conditional infinite-wedge positivity; inherited finite-height and witness premises."""
from fractions import Fraction as Q
from pathlib import Path
import json
R=Path(__file__).resolve().parent.parent; E=R/'evidence'; core=R.parent/'cert60000001/evidence'
tail=json.loads((core/'tail2500.json').read_text()); assert tail['scale_bits']==32768
H=3*10**12; q=Q(22500,H*H); a=Q(89001,179001); c=Q(8,180001)
# Under the inherited phase constraint |arg X|<=1/150, cos(arg X)>1/2.
# The total absolute X/16 weight is <=2 times the upper raw zeroth moment.
W=2*Q(int(tail['tail_raw'][0][1],16),1<<32768)
base=q/a*((1+q)/a)**66
assert W/c<512 and base<Q(3,5) and 512*Q(3,5)**13<1
# Small j covered by the finite-height phase estimate; 1 radian < pi/2.
assert Q(13,H)+792*q/(1-q)<1
# All degrees through 11999 are covered by the same phase estimate.
assert Q(12000,H)+11999*q/(1-q)<1
checks=0
# Exact rational tests of the uniform ratio bound, not direct Xi evaluations.
for j in range(13,33):
    for k in (0,j,10*j,32*j,64*j,66*j):
        ratio=W/c*(q/a)**j*((1+q)/a)**k
        assert ratio<512*Q(3,5)**j<1;checks+=1
# Sample the small-index part without exponentiating enormous rationals.
for j in range(13):
    for k in range(66*j+1):
        assert Q(j+1,H)+k*q/(1-q)<1;checks+=1
out=dict(classification='CONDITIONAL_ANALYTIC_NOT_RH_PROOF',H=H,wedge_slope=66,j_cutoff=13,weight_upper_approx=float(W),ratio_base_approx=float(base),weight_over_witness_upper=512,base_upper='3/5',finite_degree=11999,finite_comparisons=12000*12001//2,exact_sample_checks=checks)
(E/'wedge_certificate.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
