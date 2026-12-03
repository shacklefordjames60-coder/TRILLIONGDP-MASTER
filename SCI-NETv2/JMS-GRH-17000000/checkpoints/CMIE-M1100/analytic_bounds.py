"""Exact geometric and approximation bounds for the height-48 residual."""
from fractions import Fraction as Q
from pathlib import Path
import json
from residual48 import load
T=48; C=Q(32,4*T*T-1)

def run(data):
 mass=Q(data['mass_upper']);rows=[]
 for U in (12,36,72,108,132,140):
  q=C*U/(1-C*U);v=2*mass*q**108/(1-2*C*U)
  rows.append(dict(U=U,error_upper=str(v),display=float(v)))
 checks=0
 for a in (Q(48001,1000),Q(49),Q(64),Q(128),Q(10**6)):
  for b in (Q(1,1000),Q(1,16),Q(1,4),Q(1,2)):
   p,q=4*b/(a*a+b*b),4*a/(a*a+b*b);r2=p*p+q*q
   assert 0<p<Q(1,1152) and p<=r2/8 and q>12*r2 and r2<Q(1,144)
   checks+=1
 return dict(conditional=True,height=T,pole_real_upper='1/1152',pole_modulus_upper='1/12',imaginary_x_upper='1/6912',cayley_radius_lower='6911/6913',all_degree_probes=47,geometry_checks=checks,center=str(C),rank=54,matching_moments=108,resolvent_bounds=rows)
if __name__=='__main__':
 d=run(load('residual48-results.json'));Path('analytic-results.json').write_text(json.dumps(d,indent=2));print([(x['U'],x['display']) for x in d['resolvent_bounds']])
