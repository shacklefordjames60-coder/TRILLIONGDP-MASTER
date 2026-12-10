"""Subdivide inherited bands, with exact dyadic exponent rounding."""
from pathlib import Path
from fractions import Fraction as Q
from math import ceil,isqrt
import json
R=Path(__file__).resolve().parent.parent; E=R/'evidence'; D=1792; W=20; M=1<<W; kap=Q(225,224)
old=json.loads((R.parent/'cert18000000001/evidence/segment_input.json').read_text())['rows']; new=json.loads((R.parent/'cert9000000001/evidence/radius4_bounds.json').read_text())['bands']
def ec(x):
 a,b=x.numerator,x.denominator;d=a.bit_length()-b.bit_length();return d+(a>(b<<d) if d>=0 else (a<<(-d))>b)
def sqfloor(v):return Q(isqrt(v.numerator*M*M//v.denominator),M)
def bands(rows):
 out=[]
 for row in rows:
  x,u=map(Q,row['x']);y,v=map(Q,row['y']);dx=u-x;dy=v-y
  for i in range(4):
   X=x+Q(i,4)*dx;Y=y+Q(i,4)*dy;U=X+dx/4;V=Y+dy/4;d=U-X;e=V-Y;dn=d*d+e*e
   t=max(Q(0),min(Q(1),-(X*d+Y*e)/dn));lo=(X+t*d)**2+(Y+t*e)**2;hi=max(X*X+Y*Y,U*U+V*V);assert lo>0
   num=kap**2-2*kap*min(X,U);ker=1+num/(lo if num>=0 else hi);assert ker>0
   j=min(row['j']*8,ec((kap**2/lo)**(D//2)));k=min(row['k']*8,ec(ker**(D//2)))
   low=sqfloor(lo);high=sqfloor(dn)+Q(1,M);assert low>0 and low**2<=lo and high**2>=dn
   w=ceil(M*high/(3*low));out.append((row['logerror'],j,k,w))
 return out
rr=[bands(old),bands(new)];header='#define FD 1792\n#define FN %d\n'%len(rr[0]);assert len(rr[0])==len(rr[1]);out=[]
for i,r in enumerate(rr):
 header+='static const int fine%d[][4] = {\n'%i+''.join(' {%d,%d,%d,%d},\n'%x for x in r)+'};\n';out.append(dict(bands=len(r),sum_weight_upper=str(Q(sum(a[3] for a in r),M)),max_weight=max(a[3] for a in r)))
(R/'source/fine_bounds.h').write_text(header);(E/'fine_bounds.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
