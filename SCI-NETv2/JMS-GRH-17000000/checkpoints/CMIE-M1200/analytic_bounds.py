from fractions import Fraction as Q
from pathlib import Path
import json
from residual64 import load
T=64; C=Q(32,4*T*T-1)
def run(data):
 mass=Q(data['mass_upper']);rows=[]
 for U in (32,64,128,192,240,250):
  q=C*U/(1-C*U);v=2*mass*q**100/(1-2*C*U)
  rows.append(dict(U=U,error_upper=str(v),display=float(v)))
 checks=0
 for a in (Q(64001,1000),Q(65),Q(80),Q(128),Q(10**6)):
  for b in (Q(1,1000),Q(1,16),Q(1,4),Q(1,2)):
   p,q=4*b/(a*a+b*b),4*a/(a*a+b*b);r2=p*p+q*q
   assert 0<p<Q(1,2048) and p<=r2/8 and q>16*r2 and r2<Q(1,256)
   checks+=1
 return dict(conditional=True,height=T,pole_real_upper='1/2048',pole_modulus_upper='1/16',imaginary_x_upper='1/16384',cayley_radius_lower='16383/16385',all_degree_probes=63,geometry_checks=checks,center=str(C),rank=50,matching_moments=100,resolvent_bounds=rows)
if __name__=='__main__':
 d=run(load('residual64-results.json'));Path('analytic-results.json').write_text(json.dumps(d,indent=2));print([(x['U'],x['display']) for x in d['resolvent_bounds']])
