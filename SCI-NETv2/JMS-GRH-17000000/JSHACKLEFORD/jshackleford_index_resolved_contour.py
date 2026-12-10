from pathlib import Path
from collections import Counter
import json
R=Path(__file__).resolve().parent.parent;E=R/'evidence';P=R.parent/'cert85000001/evidence';N=4096;B=8192;S=1<<B
# Conservative integer envelope using authenticated previous function error and lower modulus.
# On |s|<=699/700, derivative error <=700 e. Polynomial derivative <= U.
# Upper bound uses L-e>=L/2, with L=2^-412, e=2^-7123.
p=[int(x,16) for x in (P/'deflated_polynomial_p8192.txt').read_text().splitlines()];assert len(p)==2501 and all(x==0 for x in p[2449:]);assert p[0]>0
U=sum(i*abs(x) for i,x in enumerate(p)); ubits=U.bit_length()-B
# e/L and U*e/[L(L-e)] plus N*P(0)*2^-8192/(L-e)
# Sum three positive terms with maximum exponent plus two.
assert 7123>413
p0bits=p[0].bit_length()-B
exponents=[10-7123+412,ubits-7123+825,N.bit_length()+p0bits-B+413]
logbits=max(exponents)+2
assert 5625**112<2*5592**112
assert 11217**224<2**225*5592**224
# Original normalized coefficient error bounded by logerr*(375/368)^j /11200 plus final floor.
# Uniform finite difference bound using factor (743/368)^degree, ignore beneficial /11200.
errbits=max(logbits-13+(225*(N-1)+223)//224,N-1-B)+1
err=1<<(B+errbits);assert B+errbits>=0
v=[int(x,16) for x in (E/'point4096.txt').read_text().splitlines()]; old=[int(x,16) for x in (P/'point_logder.txt').read_text().splitlines()];assert len(v)==N and v[:2500]==old
row=[];a,b=1,1
for g in v:
 row.append((g*a)//(11200*b));a*=225;b*=224
assert row[:2500]==[int(x,16) for x in (P/'correlated_point_moments.txt').read_text().splitlines()]
(E/'moments4096.txt').write_text(''.join(f'{x:x}\n' for x in row))
counts=Counter();regions=Counter();mi=None;at=None;firstbad=N;newpos=0
# Degree-specific error bound reduces overestimation for lower degree.
# alpha=5625/5592, alpha<2^(1/112), 1+alpha<2^(225/224).
# normalized logder factor 1/11200<2^-13, floor term 2^k*2^-8192.
# each index uses ceil((2j+225k)/224) rather than the total degree.
mins={}; max_relative_margin=None
for k in range(N):
 for j,m in enumerate(row):
  bits=max(logbits-13+(2*j+225*k+223)//224,k-B)+1;e=1<<(B+bits);l=m-e;u=m+e;st='positive' if l>0 else 'negative' if u<0 else 'inconclusive';counts[st]+=1;regions[('historical_' if j+k<2500 else 'new_')+st]+=1
  if l<=0:firstbad=min(firstbad,j+k)
  if j+k not in mins or l<mins[j+k]:mins[j+k]=l
  if mi is None or l<mi:mi=l;at=[j,k]
 row=[a-b for a,b in zip(row,row[1:])]
out=dict(terms=N,polynomial_degree=2448,logder_error_exponent=logbits,log_error_component_exponents=exponents,derivative_upper_exponent=ubits,uniform_difference_error_exponent=errbits,counts=dict(counts),regions=dict(regions),complete_through=firstbad-1,minimum_lower_exponent=mi.bit_length()-1-B if mi>0 else None,minimum_at=at,complete_prefix_minimum_lower_exponent=min(mins[d] for d in range(firstbad)).bit_length()-1-B if firstbad else None,classification='CONDITIONAL_CORRELATED_NUMERICAL_NOT_RH_PROOF')
(E/'triangle4096.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
