"""Exact rational regression for JS-SLS/JS-BHW; not zeta-zero evaluations."""
from fractions import Fraction as Q
from math import isqrt, factorial
from collections import Counter
from pathlib import Path
import json
C=22500; K=2500; m0=10**11; n0=m0*m0; L=Q(3); a=Q(11,5); w=Q(7,5); h=Q(1,100000); m=m0
H=3*10**12; q=Q(C,H*H); S=Q(9999,10000)/q; J=int(K*S)-1
# count geometry
assert L**2==Q(C,K)
assert L*m*(1-h)>Q(11,4)**26
assert Q(1038,10000)+Q(2573,60000)+Q(93675,260000)<Q(51,100)
assert Q(51,100)*(1+h/26)<Q(52,100)
assert (1-Q(2,26)-2*h/26)/Q(44,7)>Q(14,100)
assert L*(2*w*Q(14,100)-Q(1,25))>Q(104,100)
assert (1+h/26)/6+Q(104,100)/L<Q(53,100)
assert 1+6/L<=3
# phase (central and witness separately)
assert a*(2+a/m)/(1-a/m)**3<Q(4401,1000)
assert w*(2+w/m)/(1-w/m)**3<Q(2801,1000)
assert Q(2*K)/(1-a/m)**5<5001
phase=Q((m+1)**2,3*m)*(Q(4401,1000*m)+Q(5001,m*m)); assert phase<Q(3,2)
wp=Q((m+1)**2,3*m)*(Q(2801,1000*m)+Q(5001,m*m));assert wp<1
# alternating cosine lower bound >1/2 at x=1.
assert 1-Q(1,2)+Q(1,24)-Q(1,720)>Q(1,2)
# refined damping, u<=1/100
assert Q(2,C)/(1-Q(1,100))**2<Q(1,10000)
assert Q(K,n0)/(1-h)**2<Q(1,100)
vl=(1+w/m)**-2;vh=(1-w/m)**-2
assert L**2*(m-w)**2>8*(m+1)**2
assert Q((m+1)**2)*max(1-vl,vh-1)**2/(2*vl**2)<4
assert Q(n0,8*n0-1)<Q(13,100)
assert Q(K,2)*(vh**2-1)<Q(1,100)
assert Q(K*K,n0)*vh**3/(3*(1-Q(K,n0)*vh))<Q(1,100)
assert 4+Q(13,100)+Q(2,100)<Q(42,10)
assert (2+h)**2/(2*(1+h)**4)>Q(199,100)
penalty=K*(Q(1,2)-Q(4999,10000)/(1+h)**4);assert penalty<Q(31,100)
assert Q(199,100)*a*a-Q(42,10)-Q(31,100)>5
assert Q(199,100)*((a+1)**2-a*a)>1
assert sum(Q(1,factorial(i)) for i in range(6))>Q(19,7)
assert m0>=8*10**10 and Q(n0,8*10**10)-Q(K,2)-Q(42,10)>100
ratio=2*(106*Q(7,19)**5/2+600*Q(1,2**100));assert ratio<1
# stronger near-height witness
A=Q(10001,10000); Z=A+Q(1,10**9)
def fsqrt(x):return isqrt(x.numerator//x.denominator)
glo=fsqrt(Q(H*H)/Z-Q(1,4))+1; ghi=fsqrt(Q(H*H)/A-Q(1,4))
assert H//2<glo<ghi<H and ghi-glo>7*(2*42+22)
assert A<=Q(H*H)/(ghi*ghi+Q(1,4))<=Q(H*H)/(glo*glo+Q(1,4))<=Z
c=A*q/11250;assert 1/c<2**83
loglower=A-1-(A-1)**2/2
loss=loglower-Q(9999,10000)*(Z/(1-Z*q)-1)
assert loss>Q(39,10**10) and 10**11*loss>83
assert S==399960000000000000000
assert J*J<=K*(int(S)*(J-1)+1)
assert n0<1600*399600000000000000000-1
counts=Counter()
for i in range(2001):
 t=1+Q(i-1000,1000)*h;v=1/t**2
 assert (v-1)**2/(2*max(1,v))>=Q(199,100)*(t-1)**2;counts['local_loss']+=1
 assert K*(Q(1,2)-Q(4999,10000)*v*v)<Q(31,100);counts['local_damping']+=1
for i in range(1001):
 t=1+Q(i-500,500)*a/m0;z=1/t
 assert z*abs(1-z*z)<Q(4401,1000*m0);counts['phase_kernel']+=1
 assert Q(2*K,m0*m0)*z**5<Q(5001,m0*m0);counts['phase_correction']+=1
for n in list(range(n0,n0+257))+[10**24,10**30,J]:
 m=isqrt(n);vl=(1+w/m)**-2;vh=(1-w/m)**-2
 assert Q((m+1)**2,3*m)*(Q(4401,1000*m)+Q(5001,m*m))<Q(3,2);counts['phase']+=1
 assert Q((m+1)**2,3*m)*(Q(2801,1000*m)+Q(5001,m*m))<1;counts['witness_phase']+=1
 assert n*max(1-vl,vh-1)**2/(2*vl**2)<4;counts['witness_loss']+=1
 assert Q(K,2)*(vh**2-1)<Q(1,100) and Q(K*K,n)*vh**3/(3*(1-Q(K,n)*vh))<Q(1,100);counts['witness_damping']+=1
for j in [10**11,n0,10**23,J-2,J-1]:
 assert loss*j>83;counts['wedge_ratio']+=1
 assert (j+1)**2<=K*(int(S)*j+1);counts['overlap']+=1
out=dict(classification='PROPOSED_ANALYTICAL_DERIVATION_PENDING_INDEPENDENT_REVIEW_NOT_RH_PROOF',far_threshold='2500*k >= (j+1)^2, j+1 >= 10^22',wedge_slope=int(S),full_rows=J,maximum_j=J-1,phase_upper=str(phase),phase_upper_approx=float(phase),witness_phase_upper_approx=float(wp),local_damping_penalty_upper_approx=float(penalty),tail_ratio_upper=str(ratio),tail_ratio_upper_approx=float(ratio),witness_interval=[glo,ghi],witness_loss_lower='39/10000000000',checks=dict(counts),sample_checks=sum(counts.values()),zero_count_source='https://arxiv.org/abs/2107.06506',finite_height_source='https://doi.org/10.1112/blms.12460')
p=Path(__file__).resolve().parent.parent/'evidence/sharp_local_saddle.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
