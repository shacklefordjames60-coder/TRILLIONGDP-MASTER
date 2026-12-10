from pathlib import Path
from fractions import Fraction as Q
from math import ceil
import json
R=Path(__file__).resolve().parent.parent; E=R/'evidence';old=R.parent/'cert700000001/evidence'; core=R.parent/'cert60000001/evidence'
r=Q(699,700);q=Q(224,225);alpha=Q(5625,5592)
base=json.loads((E/'expanded_bounds7500.json').read_text());tail=json.loads((core/'tail2500.json').read_text());p1=16*700*Q(int(tail['tail_raw'][0][1],16),1<<32768)/(1-Q(1,45000));e=Q(int((old/'deflation_error.txt').read_text(),16),1<<20000)
Lg=Q(1,2**208);Mg=p1/(1-r*q)
def ec(x):
 a,b=x.numerator,x.denominator;d=a.bit_length()-b.bit_length();return d+(a>(b<<d) if d>=0 else (a<<(-d))>b)
rows=[]
for i in range(32):
 lo=Q(i,32);hi=Q(i+1,32);b=r*(hi+Q(1,150));L=Lg;M=Mg
 if q*b<1:
  A=p1*b/(1-q*b); L=max(L,Q(1,2**(2+ceil(3*A/2))));M=min(M,p1/(1-q*b))
 assert L>e
 log=ec((700+M)*e/(L-e));j=ec(alpha**224);k=ec((1+alpha*alpha-2*alpha*lo)**112)
 rows.append(dict(lo=str(lo),hi=str(hi),modulus_exponent=ec(L),logerror=log,j=j,k=k))
(R/'source/sector_bounds.h').write_text('static const int sectors[][3] = {\n'+''.join(' {%d,%d,%d},\n'%(x['logerror'],x['j'],x['k']) for x in rows)+'};\n#define N_SECTORS 32\n')
(E/'sector_bounds.json').write_text(json.dumps(rows,indent=2)+'\n');print('right sectors',len(rows),'first',rows[0],'last',rows[-1])
