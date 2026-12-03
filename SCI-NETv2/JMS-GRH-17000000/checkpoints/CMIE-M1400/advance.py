"""M0.1250: exact conditional band and pole geometry; no universal proof."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
from replay import check
from band64 import run as old_band
sys.set_int_max_str_digits(0)
T=72; R0=18000; R=36660; K=163; P=Q(25,16)
C=Q(19997,20000); S=Q(9,25); q=Q(16,T*T); GRID=10**10

def load(p):return json.loads(Path(p).read_text())
def inputs():
    parent=load('parent-checkpoint.json')
    if parent['conditional_complete_height']!=64 or parent['positive_simple_zeros']!=59:raise ValueError('parent scope')
    roots=sum([load(f)['rows'] for f in ('deep-brackets.json','refined-48.json','refined-64.json')],[])
    residual=load('residual64-results.json')
    inherited=old_band(residual,roots)
    if inherited!=load('band64-results.json'):raise ValueError('parent band replay')
    start=64; replay=[]
    for f in ('slab-64-68.json','slab-68-72.json'):
        d=load(f); r=check(d)
        if d['start']!=start or not r['conditional_complete']:raise ValueError('slab chain')
        start=d['height'];replay.append(r)
        for a,b in d['brackets']:roots.append(dict(lower=a['t'],upper=b['t']))
    if start!=T or len(roots)!=69:raise ValueError('scope')
    prev=Q(0)
    for row in roots:
        a,b=Q(row['lower']),Q(row['upper'])
        if not prev<a<b<T:raise ValueError('root order')
        prev=b
    return roots,residual,replay

def ratio_upper(k,r,L,U,c=C,mass=S):
    if not q<L<=U<1 or k<1 or r<0:raise ValueError('ratio domain')
    v=min(q,Q(k)/(c*(k+r)))
    a,b=v.as_integer_ratio(); e,f=(1-c*v).as_integer_ratio(); l,d=L.as_integer_ratio(); g,h=(1-U).as_integer_ratio()
    num=mass.numerator*a**k*e**r*d**(k+1)*h**r
    den=mass.denominator*b**k*f**r*l**(k+1)*g**r
    return Q((num*10**12+den-1)//den,10**12)

def compute(roots,residual):
    if len(roots)!=69:raise ValueError('root count')
    mass=(Q(residual['moments'][0][1])-sum(16/Q(row['upper'])**2 for row in roots[59:]))*Q(4*T*T+1,4*T*T-1)
    if not 0<mass<S:raise ValueError('mass')
    damping=2*(1-Q(1,2*T*T)-C)-(1-C*C)*q
    # beta/alpha >= v(cos(alpha)-v) >= (15/a^2), a>=T.
    lower_beta=16*(1-Q(1,2*T*T)-q)*Q(4*T*T,4*T*T+1)
    pos2=Q(4*K**3,27*15*R0)
    neg=max(Q(0),Q(16*R,T*(T*T-16))-Q(1,T))
    if damping<0 or lower_beta<15 or pos2>P*P or neg>P:raise ValueError('analytic inequalities')
    row=roots[53];L=Q((16/Q(row['upper'])**2*GRID).__floor__(),GRID);U=Q((16/Q(row['lower'])**2*GRID).__ceil__(),GRID)
    ratio=ratio_upper(K,R,L,U)
    if ratio>=1:raise ValueError('tail')
    return dict(height=T,known_nodes=len(roots),mass_upper=str(mass),mass_display=float(mass),conservative_mass=str(S),inherited_order=R0,r_max=R,all_k=True,phase_k_max=K-1,tail_k_min=K,damping_constant=str(C),damping_margin=str(damping),lower_beta_coefficient=str(lower_beta),phase_positive_squared=str(pos2),phase_negative=str(neg),phase_threshold=str(P),known_node=54,known_lower=str(L),known_upper=str(U),tail_ratio_upper=str(ratio),tail_ratio_display=float(ratio),conditional=True,universal='OPEN')

def geometry():
    z=Q(16,T**3);return dict(height=T,laplace_real_upper=str(Q(2,T*T)),laplace_modulus_upper=str(Q(4,T)),imaginary_node_upper=str(z),cayley_radius_lower=str((1-z)/(1+z)),all_degree_probes=(Q(T)-Q(65,4*T)).__floor__())

if __name__=='__main__':
    roots,residual,replay=inputs(); d=compute(roots,residual); out=dict(band=d,contours=replay,geometry=geometry(),new_brackets=[{'index':i,'lower':v['lower'],'upper':v['upper'],'midpoint_display':float((Q(v['lower'])+Q(v['upper']))/2)} for i,v in enumerate(roots[59:],60)])
    Path('results.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in d.items() if k!='mass_upper'},indent=2));print(geometry())
