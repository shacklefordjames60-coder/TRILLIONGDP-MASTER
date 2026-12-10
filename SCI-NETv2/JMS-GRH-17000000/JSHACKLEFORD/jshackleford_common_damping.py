"""Exact rational checks for JS-CDS/JS-TCE; synthetic samples, not zero evaluations."""
from fractions import Fraction as Q
from collections import Counter
from math import isqrt
from pathlib import Path
import json
C=22500; K=784; m0=10**10; n0=m0*m0; L=Q(75,14); S=399600000000000000000; J=K*S-1
m=m0
assert L*L==Q(C,K)
assert L*(m-1)>Q(11,4)**24  # log(T-L)>24, e<11/4
assert Q(1038,10000)+Q(2573,60000)+Q(93675,240000)<Q(54,100)
assert Q(54,100)*(1+Q(1,24*m))<Q(55,100)
assert (1-Q(2,24)-Q(2,24*m))/7>Q(13,100)
assert L*(Q(26,100)-Q(1,20))>Q(11,10)
assert 2+6/L< Q(16,5)  # use 3L bound via sharper endpoint errors below
# On [T/2,2T], M'<=2 log T is wasteful: M'<=log T (2pi>6, log 2<1).
assert 1+6/L<3
assert Q(4)*(2+Q(4,m))/(1-Q(4,m))**3<Q(801,100)
assert Q(2*K)/(1-Q(4,m))**5<1569
phase=Q((m+1)**2,m)/L*(Q(801,100*m)+Q(1569,m*m));assert phase<Q(3,2)
x=Q(3,2);assert 1-x*x/2+x**4/24-x**6/720>Q(1,16)
assert Q(8,C)<Q(1,1000)
vl=(1+Q(1,m))**-2; vh=(1-Q(1,m))**-2
assert L*L*(m-1)**2>2*(m+1)**2
assert Q((m+1)**2)*max(1-vl,vh-1)**2/(2*vl**2)<3
assert Q(K,2)*(vh**2-1)<1
assert Q(K*K,n0)*vh**3/(3*(1-Q(K,n0)*vh))<1
assert Q(K,n0)*Q(1000,999)**2<Q(1,2)
assert (1+Q(1001,1000))**2/(2*Q(1001,1000)**4)>Q(199,100)
penalty=K*(Q(1,2)-Q(499,1000)*Q(1000,1001)**4);assert penalty<3
assert Q(199,100)*16-10>21 and Q(199,100)*(5**2-4**2)>1
assert m0>8000000 and Q(n0,8000000)-399>100
ratio=16*(Q(240,2**21)+Q(420,2**100));assert ratio<1
assert J*J<=K*(S*(J-1)+1)
assert Q(99,70)**2>2
checks=Counter()
for i in range(2001):
 t=Q(999,1000)+Q(i,10**6);v=1/t**2
 assert (v-1)**2/(2*max(1,v))>=Q(199,100)*(t-1)**2;checks['local_loss']+=1
 assert Q(K)*(Q(1,2)-Q(499,1000)*v*v)<3;checks['common_damping']+=1
for i in range(801):
 t=1+Q(i-400,100*m0);z=1/t
 assert z*abs(1-z*z)<Q(801,100*m0);checks['phase_kernel']+=1
 assert Q(2*K,m0*m0)*z**5<Q(1569,m0*m0);checks['phase_correction']+=1
for n in list(range(n0,n0+257))+[10**22,10**24,J]:
 m=isqrt(n);vl=(1+Q(1,m))**-2;vh=(1-Q(1,m))**-2
 assert Q((m+1)**2,m)/L*(Q(801,100*m)+Q(1569,m*m))<Q(3,2);checks['phase']+=1
 assert n*max(1-vl,vh-1)**2/(2*vl**2)<3;checks['witness_loss']+=1
 assert Q(K,2)*(vh**2-1)<1 and Q(K*K,n)*vh**3/(3*(1-Q(K,n)*vh))<1;checks['witness_damping']+=1
for j in [n0,10**22,10**23,J-2,J-1]:
 assert (j+1)**2<=K*(S*j+1);checks['overlap']+=1
for r in range(1793):
 old=Q(1792+r,1792)
 new=Q((70*1792+58*r if 2*r<=1792 else 58*1792+82*r),70*1792)
 assert 1<=new<=old;checks['chord_vs_old']+=1
 # exact proof of upper power bound by rational integer comparison
 assert new**1792>=2**r;checks['chord_power']+=1
out=dict(classification='ANALYTICAL_DERIVATION_PENDING_INDEPENDENT_REVIEW_NOT_RH_PROOF',far_threshold='784*k >= (j+1)^2, j+1 >= 10^20',wedge_slope=S,full_rows=J,maximum_j=J-1,phase_upper=str(phase),phase_upper_approx=float(phase),local_damping_penalty_upper=str(penalty),tail_ratio_upper=str(ratio),tail_ratio_upper_approx=float(ratio),checks=dict(checks),sample_checks=sum(checks.values()),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
p=Path(__file__).resolve().parent.parent/'evidence/common_damping.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
