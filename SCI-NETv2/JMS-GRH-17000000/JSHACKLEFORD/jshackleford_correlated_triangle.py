from pathlib import Path
from collections import Counter
import json
R=Path(__file__).resolve().parent.parent;E=R/'evidence';B=8192;S=1<<B;N=2500
v=[int(l,16) for l in (E/'point_logder.txt').read_text().splitlines()];assert len(v)==N
b=json.loads((E/'contour_bounds.json').read_text())['uniform_difference_error_bits'];err=1<<(B+b);assert B+b>=0
# -Q'/Q point series in s=t/700. Normalize to moments of Y=(5625/8)X, weight X/16.
p,q=1,1; row=[]
for g in v:
 row.append((g*p)//(11200*q));p*=225;q*=224
(E/'correlated_point_moments.txt').write_text(''.join(f'{v:x}\n' for v in row))
counts=Counter(); minimum=None; at=None
for k in range(N):
 for j,m in enumerate(row):
  l=m-err;u=m+err
  counts['positive' if l>0 else 'negative' if u<0 else 'inconclusive']+=1
  if minimum is None or l<minimum:minimum=l;at=[j,k]
 row=[a-b for a,b in zip(row,row[1:])]
a=dict(terms=N,counts=dict(counts),minimum_lower_exponent=(minimum.bit_length()-1-B if minimum>0 else None),minimum_at=at,uniform_error_exponent=b,classification='CONDITIONAL_CORRELATED_NUMERICAL_NOT_RH_PROOF')
(E/'correlated_triangle.json').write_text(json.dumps(a,indent=2)+'\n');print(a)
