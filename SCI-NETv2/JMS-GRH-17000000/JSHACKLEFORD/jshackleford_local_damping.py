"""Exact rational bounds for JS-LDS-001; synthetic checks, not new zero evaluations."""
from fractions import Fraction as Q
from math import isqrt, factorial
from collections import Counter
from pathlib import Path
import json
C=22500; K=1600; m0=10**11; n0=m0*m0; L0=Q(15,4); a=Q(11,4); w=Q(6,5); h=Q(1,100000); S=399600000000000000000; J=K*S-1
m=m0
assert L0**2==Q(C,K)
# Published explicit count: log(T-w L)>26 and endpoint errors < .52 log T.
assert L0*(m-w)>Q(11,4)**26
assert Q(1038,10000)+Q(2573,60000)+Q(93675,260000)<Q(51,100)
assert Q(51,100)*(1+w/(26*m))<Q(52,100)
assert (1-Q(2,26)-2*w/(26*m))/7>Q(13,100)
assert L0*(2*w*Q(13,100)-Q(1,40))>Q(104,100)
assert 1+6/L0<3
# Phase, witness and loss bounds, monotone in m >= m0.
assert a*(2+a/m)/(1-a/m)**3<Q(551,100)
assert Q(2*K)/(1-a/m)**5<3201
phase=Q((m+1)**2,m)/L0*(Q(551,100*m)+Q(3201,m*m))
assert phase<Q(147,100)
x=Q(147,100);assert 1-x*x/2+x**4/24-x**6/720>Q(1,12)
assert Q(8,C)<Q(1,1000)
vl=(1+w/m)**-2;vh=(1-w/m)**-2
assert L0**2*(m-w)**2>10*(m+1)**2
assert Q((m+1)**2)*max(1-vl,vh-1)**2/(2*vl**2)<3
assert Q(1,10)/(1-Q(1,10*n0))<Q(1,5)
assert Q(K,2)*(vh**2-1)<Q(1,10)
assert Q(K*K,n0)*vh**3/(3*(1-Q(K,n0)*vh))<Q(1,10)
assert Q(K,n0)/(1-h)**2<Q(1,2)
assert (2+h)**2/(2*(1+h)**4)>Q(199,100)
penalty=K*(Q(1,2)-Q(499,1000)/(1+h)**4);assert penalty<2
assert Q(199,100)*a*a-6>9
assert Q(199,100)*((a+1)**2-a*a)>1
assert sum(Q(1,factorial(i)) for i in range(6))>Q(19,7)
assert m0>=8*10**10 and Q(n0,8*10**10)-804>100
ratio=12*(480*Q(7,19)**9+840*Q(1,2**100));assert ratio<1
assert J*J<=K*(S*(J-1)+1)
# Verify overlap with the previous claimed full rows, not a new proof of the witness wedge.
assert n0<784*S-1
counts=Counter()
for i in range(2001):
 t=1+Q(i-1000,1000)*h;v=1/t**2
 assert (v-1)**2/(2*max(1,v))>=Q(199,100)*(t-1)**2;counts['local_loss']+=1
 assert K*(Q(1,2)-Q(499,1000)*v*v)<2;counts['common_damping']+=1
for i in range(1101):
 t=1+Q(i-550,200)*Q(1,m0);z=1/t
 assert z*abs(1-z*z)<Q(551,100*m0);counts['phase_kernel']+=1
 assert Q(2*K,m0*m0)*z**5<Q(3201,m0*m0);counts['phase_correction']+=1
for n in list(range(n0,n0+257))+[10**24,10**30,J]:
 m=isqrt(n);vl=(1+w/m)**-2;vh=(1-w/m)**-2
 assert Q((m+1)**2,m)/L0*(Q(551,100*m)+Q(3201,m*m))<Q(147,100);counts['phase']+=1
 assert n*max(1-vl,vh-1)**2/(2*vl**2)<3;counts['witness_loss']+=1
 assert Q(K,2)*(vh**2-1)<Q(1,10) and Q(K*K,n)*vh**3/(3*(1-Q(K,n)*vh))<Q(1,10);counts['witness_damping']+=1
for j in [n0,10**23,10**24 if 10**24<J else J//2,J-2,J-1]:
 assert (j+1)**2<=K*(S*j+1);counts['overlap']+=1
out=dict(classification='ANALYTICAL_DERIVATION_PENDING_INDEPENDENT_REVIEW_NOT_RH_PROOF',far_threshold='1600*k >= (j+1)^2, j+1 >= 10^22',wedge_slope=S,full_rows=J,maximum_j=J-1,phase_upper=str(phase),phase_upper_approx=float(phase),local_damping_penalty_upper=str(penalty),tail_ratio_upper=str(ratio),tail_ratio_upper_approx=float(ratio),checks=dict(counts),sample_checks=sum(counts.values()),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
R=Path(__file__).resolve().parent.parent;(R/'evidence/local_damping.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
