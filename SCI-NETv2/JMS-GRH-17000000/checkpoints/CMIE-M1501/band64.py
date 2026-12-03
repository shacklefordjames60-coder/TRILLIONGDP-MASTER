"""Exact certificate of an infinite index band, conditional on height 64 and moments."""
from fractions import Fraction as Q
from pathlib import Path
import json
T=64; R=18000; K=100; q=Q(1,256); c=Q(4999,5000); S=Q(39,100); GRID=10**10

def run(data,roots):
 if len(roots)!=59 or Q(data['mass_upper'])>=S:raise ValueError('scope or mass')
 # Candidate known node 47. Outward round both bounds before comparing.
 row=roots[46];a,b=Q(row['lower']),Q(row['upper']);L=Q((16/b**2*GRID).__floor__(),GRID);U=Q((16/a**2*GRID).__ceil__(),GRID)
 if not q<L<=U<1:raise ValueError('node')
 # cos(arg x)>=1-1/(2T²), so |1-x|<=1-c|x|.
 damping=2*(1-Q(1,2*T*T)-c)-(1-c*c)*q
 # Opposite arguments: low k all individual terms have positive real part.
 phase1=Q(K,T);phase2=Q(16*R,T*(T*T-16));P=Q(25,16)
 # P<pi/2; strict for phase1 as well via pi>3.125.
 if damping<0 or max(phase1,phase2)>P:raise ValueError('phase or damping')
 v=min(q,Q(K)/(c*(K+R)))
 # For k>=K, r<=R, ratio for any v in [0,q] decreases with k,
 # increases with r because U>q>=c*v. Max at K,R.
 a,b=v.as_integer_ratio();e,f=(1-c*v).as_integer_ratio();l,d=L.as_integer_ratio();g,h=(1-U).as_integer_ratio()
 num=S.numerator*a**K*e**R*d**(K+1)*h**R
 den=S.denominator*b**K*f**R*l**(K+1)*g**R
 if num>=den:raise ValueError('tail dominance')
 up=Q((num*10**12+den-1)//den,10**12)
 return dict(height=T,known_nodes=59,all_k=True,r_max=R,phase_k_max=K-1,tail_k_min=K,known_node=47,known_lower=str(L),known_upper=str(U),absolute_tail_mass_upper=str(S),damping_constant=str(c),damping_margin=str(damping),phase_bound_low_k=str(phase1),phase_bound_negative=str(phase2),phase_threshold=str(P),ratio_upper=str(up),ratio_display=float(up),conditional=True,universal='OPEN')
if __name__=='__main__':
 from residual64 import load
 roots=sum([load(f)['rows'] for f in ('deep-brackets.json','refined-48.json','refined-64.json')],[])
 d=run(load('residual64-results.json'),roots);Path('band64-results.json').write_text(json.dumps(d,indent=2));print(d)
