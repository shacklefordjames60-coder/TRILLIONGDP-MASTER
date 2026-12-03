"""M0.1251: exact conditional extension, with a fail-closed slab chain."""
from fractions import Fraction as Q
from pathlib import Path
import json
import advance as parent
from replay import check
T=76; R0=36660; R=43110; K=208; P=Q(25,16)
C=Q(19997,20000); S=Q(17,50); q=Q(16,T*T); GRID=10**10

def load(p):return json.loads(Path(p).read_text())
def inputs():
    roots,residual,replays=parent.inputs()
    old=load('parent-results.json')
    if parent.compute(roots,residual)!=old['band'] or replays!=old['contours']:raise ValueError('parent replay mismatch')
    p=load('parent1250-checkpoint.json')
    if (p['conditional_complete_height'],p['positive_simple_zeros'],p['all_index_positivity_order'])!=(72,69,R0):raise ValueError('parent scope')
    height=72; new=[]
    for path in ('slab-72-74.json','slab-74-76.json'):
        d=load(path); v=check(d)
        if d['start']!=height or not v['conditional_complete']:raise ValueError('noncontiguous or incomplete slab')
        height=d['height'];new.append(v)
        for a,b in d['brackets']:roots.append(dict(lower=a['t'],upper=b['t']))
    if height!=T or len(roots)!=74:raise ValueError('scope')
    prev=Q(0)
    for row in roots:
        a,b=Q(row['lower']),Q(row['upper'])
        if not prev<a<b<T:raise ValueError('root order')
        prev=b
    return roots,residual,new

def ratio_upper(k,r,L,U):
    if not q<L<=U<1 or k<1 or r<0:raise ValueError('ratio domain')
    v=min(q,Q(k)/(C*(k+r)))
    a,b=v.as_integer_ratio();e,f=(1-C*v).as_integer_ratio();l,d=L.as_integer_ratio();g,h=(1-U).as_integer_ratio()
    num=S.numerator*a**k*e**r*d**(k+1)*h**r
    den=S.denominator*b**k*f**r*l**(k+1)*g**r
    return Q((num*10**15+den-1)//den,10**15)

def compute(roots,residual):
    if len(roots)!=74:raise ValueError('root count')
    mass=(Q(residual['moments'][0][1])-sum(16/Q(row['upper'])**2 for row in roots[59:]))*Q(4*T*T+1,4*T*T-1)
    if not 0<mass<S:raise ValueError('mass')
    damping=2*(1-Q(1,2*T*T)-C)-(1-C*C)*q
    lower_beta=16*(1-Q(1,2*T*T)-q)*Q(4*T*T,4*T*T+1)
    pos2=Q(4*K**3,405*R0)
    neg=max(Q(0),Q(16*R,T*(T*T-16))-Q(1,T))
    if damping<0 or lower_beta<15 or pos2>P*P or neg>P:raise ValueError('analytic inequalities')
    row=roots[51];L=Q((16/Q(row['upper'])**2*GRID).__floor__(),GRID);U=Q((16/Q(row['lower'])**2*GRID).__ceil__(),GRID)
    ratio=ratio_upper(K,R,L,U)
    if ratio>=1:raise ValueError('tail')
    return dict(height=T,known_nodes=len(roots),mass_upper=str(mass),mass_display=float(mass),conservative_mass=str(S),inherited_order=R0,r_max=R,all_k=True,phase_k_max=K-1,tail_k_min=K,damping_constant=str(C),damping_margin=str(damping),lower_beta_coefficient=str(lower_beta),phase_positive_squared=str(pos2),phase_negative=str(neg),phase_threshold=str(P),known_node=52,known_lower=str(L),known_upper=str(U),tail_ratio_upper=str(ratio),tail_ratio_display=float(ratio),conditional=True,universal='OPEN')

def geometry():
    z=Q(16,T**3)
    return dict(height=T,laplace_real_upper=str(Q(2,T*T)),laplace_modulus_upper=str(Q(4,T)),imaginary_node_upper=str(z),cayley_radius_lower=str((1-z)/(1+z)),all_degree_probes=(Q(T)-Q(65,4*T)).__floor__())

def run():
    roots,residual,replays=inputs()
    return dict(band=compute(roots,residual),contours=replays,geometry=geometry(),new_brackets=[dict(index=i,lower=v['lower'],upper=v['upper'],midpoint_display=float((Q(v['lower'])+Q(v['upper']))/2)) for i,v in enumerate(roots[69:],70)])
if __name__=='__main__':
    out=run();Path('results.json').write_text(json.dumps(out,indent=2)); print(json.dumps({k:v for k,v in out['band'].items() if k!='mass_upper'},indent=2));print(out['geometry'])
