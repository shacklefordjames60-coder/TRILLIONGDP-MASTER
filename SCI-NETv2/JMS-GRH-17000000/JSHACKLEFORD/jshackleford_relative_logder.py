from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json, sys
R=Path(__file__).resolve().parent.parent; E=R/'evidence'; parent=R.parent/'cert85000001/evidence'; prev=R.parent/'cert110000001/evidence'; core=R.parent/'cert60000001/evidence'; B=8192; S=1<<B
N=int(sys.argv[1]) if len(sys.argv)>1 else 4096
p=[int(x,16) for x in (parent/'deflated_polynomial_p8192.txt').read_text().splitlines()]; assert p[0]>0 and len(p)==2501 and all(x==0 for x in p[2449:])
tail=json.loads((core/'tail2500.json').read_text()); assert tail['scale_bits']==32768
W=Q(32*int(tail['tail_raw'][0][1],16),1<<32768); assert 0<W<1
# Inherited |H-P| <2^-7123, |H|>2^-412 on unit disk. Cauchy derivative error on r=699/700 <=700e.
# Absolute sum of tail |X| <=32 mu0_upper by inherited phase bound.
r=Q(699,700); q=Q(224,225); L=Q(1,2**412); err=Q(1,2**7123)
# Relative log derivative identity: H'/H-P'/P = [(H'-P')-(H'/H)(H-P)]/P.
M=700*W/(1-r*q)
assert L>err and M>0
analytic=(700+M)*err/(L-err)
residual=N*Q(p[0],S)/S/(L-err)
logerr=analytic+residual
# smallest power of two >= given positive rational (strict since input bounds strict).
def expceil(v):
 a,b=v.numerator,v.denominator;e=a.bit_length()-b.bit_length()
 if e>=0: return e if a<=b<<e else e+1
 return e if a<<(-e)<=b else e+1
logbits=expceil(logerr)
assert 5625**112<2*5592**112 and 11217**224<2**225*5592**224
source=prev/'point4096.txt' if N==4096 else E/f'point{N}.txt'
v=[int(x,16) for x in source.read_text().splitlines()];assert len(v)==N
old=[int(x,16) for x in (prev/'point4096.txt').read_text().splitlines()]; assert v[:4096]==old
# Directly verify historical and new recurrence residual inequalities, O(N*degree) optional separate C audit.
row=[];a,b=1,1
for g in v:row.append(g*a//(11200*b));a*=225;b*=224
assert row[:4096]==[int(x,16) for x in (prev/'moments4096.txt').read_text().splitlines()]
if N!=4096:(E/f'moments{N}.txt').write_text(''.join(f'{x:x}\n' for x in row))
counts=Counter(); old_region=Counter(); firstbad=N; min_by_degree=[None]*N; newly_resolved=0; old_count=0
for k in range(N):
 for j,m in enumerate(row):
  bits=max(logbits-13+(2*j+225*k+223)//224,k-B)+1
  e=1<<(B+bits); l=m-e;u=m+e
  st='positive' if l>0 else 'negative' if u<0 else 'inconclusive';counts[st]+=1
  d=j+k
  if d<4096:
   olde=1<<(B+max(-6161-13+(2*j+225*k+223)//224,k-B)+1)
   oldpos=m>olde; old_count+=oldpos;newly_resolved+=not oldpos and l>0;old_region[st]+=1
  if l<=0:firstbad=min(firstbad,d)
  if min_by_degree[d] is None or l<min_by_degree[d]:min_by_degree[d]=l
 row=[a-b for a,b in zip(row,row[1:])]
assert old_count==8194115
out=dict(terms=N,logder_error_exponent=logbits,relative_derivative_bound_exponent=expceil(M),analytic_error_exponent=expceil(analytic),residual_error_exponent=expceil(residual),counts=dict(counts),historical_4096=dict(old_region),historical_previous_positive=old_count,newly_resolved_historical=newly_resolved,complete_through=firstbad-1,complete_prefix_minimum_lower_exponent=min(min_by_degree[:firstbad]).bit_length()-1-B if firstbad else None,classification='CONDITIONAL_CORRELATED_NUMERICAL_NOT_RH_PROOF')
(E/f'relative_triangle{N}.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
