from pathlib import Path
from fractions import Fraction as Q
import json
R=Path(__file__).resolve().parent.parent; E=R/'evidence'; base=R.parent/'cert60000001/evidence'; old=R.parent/'cert300000001/evidence'
tail=json.loads((base/'tail2500.json').read_text()); assert tail['scale_bits']==32768
u=[Q(int(v[1],16),1<<32768) for v in tail['tail_raw'][:64]]
q=Q(224,225); c=lambda k:1-Q(k*k,2*150**2)
# cos(k arg X)>=1-(k/150)^2/2. Absolute power sum <= 16 mu_(k-1)^+/c(k).
p=[16*700**k*u[k-1]/c(k) for k in range(1,65)]
A=sum(p[k-1]/k for k in range(1,65))+p[-1]*q/(65*(1-q))
# |H|>=H(0)*exp(-A)>2^-2*2^(-3A/2), since H(0)>1/4 and e<2^(3/2).
from math import ceil
bits=2+ceil(3*A/2); L=Q(1,1<<bits); e=Q(int((old/'deflation_error.txt').read_text(),16),1<<20000)
r=Q(699,700); M=p[0]/(1-r*q); B=12288; N=6000
p0=Q(int((old/'deflated_p12288.txt').open().readline(),16),1<<B)
assert L>e>0 and all(x>0 for x in p)
err=((700+M)*e+N*p0/(1<<B))/(L-e)
def expceil(v):
 a,b=v.numerator,v.denominator;d=a.bit_length()-b.bit_length();return d+(a>(b<<d) if d>=0 else (a<<(-d))>b)
res=dict(A_approx=float(A),lower_modulus_exponent=-bits,logder_error_exponent=expceil(err),function_error_exponent=expceil(e),relative_derivative_bound_exponent=expceil(M),terms=N,classification='CONDITIONAL_INHERITED_XI_PREMISES')
(E/'sharp_modulus.json').write_text(json.dumps(res,indent=2)+'\n');print(res)
