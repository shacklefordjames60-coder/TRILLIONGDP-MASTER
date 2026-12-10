"""JS-NSQ/JS-NHO exact rational constants and synthetic regression, not zeta evaluations."""
from fractions import Fraction as Q
from math import isqrt
from collections import Counter
from pathlib import Path
import json
C=22500; H=3*10**12; q=Q(C,H*H); m0=10**6; n0=m0*m0; K=156
m=m0; a=Q(1001,1000); b=Q(100100001,100000000); S=Q(999,1000)/q; J=int(K*S)-1
assert Q(C,K)>144
assert Q(11,4)**16<12*m0
assert Q(1038+2573,10000)+Q(93675,10000)/16<Q(19,20)
assert Q(19,20)*(1+Q(1,16*m0))<1
assert (1-Q(2,16)-Q(2,16*m0))/7>Q(3,25)
assert 12*(Q(6,25)-Q(1,20))>2
assert 2+Q(6,12)<3
assert Q(8)*(2+Q(8,m))/(1-Q(8,m))**3<17
assert Q(2*C,144)/(1-Q(8,m))**5<314
phase=Q((m+1)**2,12*m)*(Q(17,m)+Q(314,m*m)); assert phase<Q(3,2)
x=Q(3,2); assert 1-x*x/2+x**4/24-x**6/720>Q(1,16)
vlo=(1+Q(1,m))**-2; vhi=(1-Q(1,m))**-2
assert 144*(m-1)**2>2*(m+1)**2
assert Q((m+1)**2)*(max(1-vlo,vhi-1))**2/vlo<5
assert Q(K)*vhi**2/(2*(1-Q(K,n0)*vhi))<79
assert (1+Q(101,100))**2/(2*Q(101,100)**4)>Q(19,10)
assert Q(9,32)>Q(1,4)
assert Q(19,10)*(9**2-8**2)>1
assert m0>80000 and Q(n0,80000)-86>100
# e>2; 19/10*64 - 86 = 35.6; geometric shell sum <2 first term.
assert Q(19,10)*64-86>35
ratio=16*(Q(240,2**35)+Q(420,2**100)); assert ratio<1
# Verified witness interval with gamma below H, no individual root computed.
def fsqrt(x):return isqrt(x.numerator//x.denominator)
glo=fsqrt(Q(H*H)/b-Q(1,4))+1; ghi=fsqrt(Q(H*H)/a-Q(1,4))
assert H//2<glo<ghi<H and (ghi-glo)>7*(2*42+22)
assert a<=Q(H*H)/(ghi*ghi+Q(1,4))<=Q(H*H)/(glo*glo+Q(1,4))<=b
c=a*q/11250; assert 1/c<2**83
log_a_lower=a-1-(a-1)**2/2
loss=log_a_lower-Q(999,1000)*(b/(1-b*q)-1)
assert loss>Q(49,10**8) and 2*10**8*loss>83
assert S==399600000000000000000
assert J==62337599999999999999999
assert J*J<=K*(int(S)*(J-1)+1)
counts=Counter()
for i in range(2001):
 t=Q(99,100)+Q(i,100000); v=1/t**2; gap=(v-1)**2/(2*max(1,v))
 assert gap>=Q(19,10)*(t-1)**2; counts['local_loss']+=1
for i in range(1601):
 t=1+Q(i-800,100*m0);z=1/t
 assert z*abs(1-z*z)<=Q(17,m0);counts['phase_kernel']+=1
 assert Q(2*C,144*m0*m0)*z**5<=Q(314,m0*m0);counts['phase_correction']+=1
for n in list(range(n0,n0+257))+[10**14,10**18,J]:
 m=isqrt(n);v0=(1+Q(1,m))**-2;v1=(1-Q(1,m))**-2
 assert Q((m+1)**2,12*m)*(Q(17,m)+Q(314,m*m))<Q(3,2);counts['phase']+=1
 assert n*max(1-v0,v1-1)**2/v0<5;counts['witness_loss']+=1
 assert Q(K)*v1**2/(2*(1-Q(K,n)*v1))<79;counts['witness_damping']+=1
for j in [2*10**8,10**12,10**18,J-2,J-1]:
 assert loss*j>83;counts['witness_ratio']+=1
 assert (j+1)**2<=K*(int(S)*j+1);counts['overlap']+=1
out=dict(classification='ANALYTIC_DERIVATION_WITH_PUBLISHED_THEOREMS_NOT_RH_PROOF',far_threshold='156*k >= (j+1)^2, j+1 >= 10^12',wedge_slope=int(S),full_rows=J,maximum_j=J-1,phase_upper=str(phase),tail_ratio_upper=str(ratio),tail_ratio_upper_approx=float(ratio),witness_height_interval=[glo,ghi],witness_loss_lower='49/100000000',sample_checks=sum(counts.values()),checks=dict(counts),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
p=Path(__file__).resolve().parent.parent/'evidence/narrow_saddle.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
