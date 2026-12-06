"""Exact integral Taylor remainder on a horizontal strip.
Conditional on 0<phi(u)<=exp(u/2-exp(u)) on u>=0 and moment identity.
For p=2K+2, real Taylor integral remainder gives |cos(zu)-P|<=|zu|^p exp(Bu)/p!
when |Im z|<=B. Split at U=8. The main part is <=m_K U^2 exp(BU).
Tail log derivative <= (B+1/2)+p/U-exp(U)<0; integrate tangent envelope.
Use 2<e<3 and a rational partial exponential sum, no floating acceptance.
"""
from fractions import Fraction as Q
from math import factorial,ceil,floor
from pathlib import Path
import json
import local_contour25 as C

def bound(errors,m_hi,R,B,U=8):
 K=len(errors)-1;p=2*K+2
 EL=sum((Q(U**j,factorial(j)) for j in range(40)),Q(0));E0=floor(EL)
 rate=Q(E0)-B-Q(1,2)-Q(p,U);C.require(rate>0,'tail rate')
 power=floor(Q(E0)-(B+Q(1,2))*U);C.require(power>0,'tail exponent')
 I=m_hi*U**2*3**ceil(B*U)+Q(2*U**p,2**power)/rate
 tail=I*Q(R**p,factorial(p));coef=sum(e*R**(2*k) for k,e in enumerate(errors))
 return tail+coef+Q(len(errors),C.S),{'cutoff':U,'exponential_lower_integer':E0,'tail_rate':str(rate),'imaginary_bound':str(B)}

def last_upper(paths):return min(Q(json.loads(Path(p).read_text())['moments'][-1][1]) for p in paths)
