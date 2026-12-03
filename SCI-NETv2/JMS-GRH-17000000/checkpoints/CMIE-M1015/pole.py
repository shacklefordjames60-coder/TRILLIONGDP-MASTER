"""Exact inverse coordinate maps and strip/cusp count contract."""
from fractions import Fraction as Q
import json
from pathlib import Path

def pole(a,b):
 a,b=Q(a),Q(b);d=a*a+b*b
 if not a or not d:raise ValueError('invalid ordinate')
 return 4*b/d,4*a/d

def inverse(p,q):
 p,q=Q(p),Q(q);d=p*p+q*q
 if not d:raise ValueError('origin')
 return 4*q/d,4*p/d

def cap(p,q,T):
 p,q,T=Q(p),Q(q),Q(T);d=p*p+q*q
 return p>0 and d>0 and p<=d/8 and abs(q)>T*d/4 and d<16/T**2 and p<2/T**2

def bounds(T):
 T=Q(T);e=16/T**3
 return {'height':str(T),'laplace_real_upper':str(2/T**2),'laplace_modulus_upper':str(4/T),'cusp_q_over_modulus_squared_lower':str(T/4),'imaginary_node_upper':str(e),'cayley_radius_lower':str((1-e)/(1+e)),'rational_probe_max':int(T-Q(65,4)/T)}

def result():
 rows=[]
 for a in [Q(36001,1000),37,40,64,128,1024]:
  for b in [Q(1,2),Q(1,8),Q(1,100),Q(1,1000000)]:
   p,q=pole(a,b)
   assert inverse(p,q)==(a,b) and cap(p,q,36) and cap(p,-q,36)
   rows.append({'a':str(a),'b':str(b),'p':str(p),'q':str(q)})
 # Synthetic off-axis nodes with multiplicities; algebraic normalized residue count.
 synthetic=[(Q(33),Q(1,4),2),(Q(33),-Q(1,4),2),(Q(34),Q(0),1),(Q(38),Q(1,4),3),(Q(38),-Q(1,4),3)]
 # Synthetic conjugation-symmetric model only.
 full=sum(m for a,b,m in synthetic if 32<a<36)
 real=sum(m for a,b,m in synthetic if 32<a<36 and b==0)
 from contour import winding
 cs=[(Q(32),-Q(1,2)),(Q(36),-Q(1,2)),(Q(36),Q(1,2)),(Q(32),Q(1,2))]
 exact_winding=sum(m*winding([(p-a,q-b) for p,q in cs]) for a,b,m in synthetic)
 assert full-real==4 and exact_winding==full
 return {'previous':bounds(32),'new':bounds(36),'exact_geometry_checks':len(rows)*2,'geometry_rows':rows,'synthetic_slab_total':full,'synthetic_factor_winding':exact_winding,'synthetic_real_multiplicity':real,'synthetic_nonreal_count':full-real,'synthetic_only':True}
if __name__=='__main__':Path('pole-results.json').write_text(json.dumps(result(),indent=2))
