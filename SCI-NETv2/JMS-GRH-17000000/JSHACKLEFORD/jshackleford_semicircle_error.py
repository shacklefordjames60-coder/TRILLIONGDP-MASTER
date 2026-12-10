from pathlib import Path
from fractions import Fraction as Q
from math import ceil
import json
R=Path(__file__).resolve().parent.parent;E=R/'evidence';N=6400;B=12288
old=R.parent/'cert60000001/evidence';tail=json.loads((old/'tail2500.json').read_text());assert tail['scale_bits']==32768
u=[Q(int(v[1],16),1<<32768) for v in tail['tail_raw'][:64]];q=Q(224,225);r=Q(699,700)
p=[16*700**k*u[k-1]/(1-Q(k*k,45000)) for k in range(1,65)]
A=sum(p[k-1]/k for k in range(1,65))+p[-1]*q/(65*(1-q));Aleft=p[0]/(150-q)
L=Q(1,2**(2+ceil(3*A/2)));Ll=Q(1,2**(2+ceil(3*Aleft/2)))
e=Q(int((E/'deflation_error.txt').read_text(),16),1<<20000);p0=Q(int((E/'deflated_p12288.txt').open().readline(),16),1<<B)
assert 0<e<L<=Ll and p0>0
M=p[0]/(1-r*q);Ml=p[0]/(1-q/150)
err=lambda m,l:((700+m)*e+N*p0/(1<<B))/(l-e)
def ec(v):
 a,b=v.numerator,v.denominator;d=a.bit_length()-b.bit_length();return d+(a>(b<<d) if d>=0 else (a<<(-d))>b)
a=Q(5625,5592);assert a**112<2 and (1+a)**224<2**225 and (1+a*a)**112<2**113
out=dict(terms=N,global_modulus_exponent=ec(L),left_modulus_exponent=ec(Ll),function_error_exponent=ec(e),global_log_error_exponent=ec(err(M,L)),left_log_error_exponent=ec(err(Ml,Ll)),left_log_majorant=float(Aleft),global_log_majorant=float(A),classification='CONDITIONAL_INHERITED_XI_PREMISES');(E/'arc_bounds.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
