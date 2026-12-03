"""Exact analytic bands and unbounded wedge, conditional on verified inputs."""
from fractions import Fraction as Q
from pathlib import Path
import math,json,sys
import next_band as parent
from replay import check
sys.set_int_max_str_digits(0)
P=Q(157,100); B=Q(159,10); C=Q(19997,20000); GRID=10**12; ROUND=10**18

def load(p):return json.loads(Path(p).read_text())
def node(row):return Q((16/Q(row['upper'])**2*GRID).__floor__(),GRID),Q((16/Q(row['lower'])**2*GRID).__ceil__(),GRID)
def ratio(k,r,q,S,L,U):
    if not 0<q<L<=U<1 or k<1 or r<0:raise ValueError('ratio domain')
    v=min(q,Q(k)/(C*(k+r))); a,b=v.as_integer_ratio();e,f=(1-C*v).as_integer_ratio();l,d=L.as_integer_ratio();g,h=(1-U).as_integer_ratio()
    n=S.numerator*a**k*e**r*d**(k+1)*h**r
    m=S.denominator*b**k*f**r*l**(k+1)*g**r
    return Q((n*ROUND+m-1)//m,ROUND)
def proposal(roots,k,r,q,S):
    v=float(min(q,Q(k)/(C*(k+r))))
    arr=[]
    for i,row in enumerate(roots,1):
        L,U=node(row)
        if L>q and U<1:
            est=math.log(float(S/L))+k*math.log(v/float(L))+r*math.log((1-float(C)*v)/(1-float(U)))
            arr.append((est,i,L,U))
    return min(arr)
def phase(T,previous,R,K):
    q=Q(16,T*T); lower=16*(1-Q(1,2*T*T)-q)*Q(4*T*T,4*T*T+1)
    damping=2*(1-Q(1,2*T*T)-C)-(1-C*C)*q
    pos=Q(4*K**3)/(27*B*previous)
    neg=max(Q(0),Q(16*R,T*(T*T-16))-Q(1,T))
    if not (lower>=B and damping>=0 and pos<=P*P and neg<=P):raise ValueError('phase')
    return dict(lower_beta=str(lower),damping_margin=str(damping),positive_phase_squared=str(pos),negative_phase=str(neg))
def mass_for(T,roots,res):
    mass=(Q(res['moments'][0][1])-sum(16/Q(row['upper'])**2 for row in roots[59:]))*Q(4*T*T+1,4*T*T-1)
    S=Q((mass*1000).__ceil__(),1000)
    if not 0<mass<=S:raise ValueError('mass')
    return mass,S

def band(T,previous,roots,res):
    q=Q(16,T*T);mass,S=mass_for(T,roots,res)
    R=((P+Q(1,T))*T*(T*T-16)/16).__floor__()
    K=1
    while Q(4*(K+1)**3)<=27*B*previous*P*P:K+=1
    pp=phase(T,previous,R,K); _,i,L,U=proposal(roots,K,R,q,S)
    rr=ratio(K,R,q,S,L,U)
    if rr>=1:raise ValueError(('tail',T,K,R,float(rr)))
    return dict(height=T,known_nodes=len(roots),previous_order=previous,r_max=R,K=K,phase_threshold=str(P),phase_lower_coefficient=str(B),damping=str(C),known_node=i,L=str(L),U=str(U),tail_ratio_upper=str(rr),tail_ratio_display=float(rr),mass_upper=str(mass),mass_display=float(mass),S=str(S),**pp)
def wedge(T,R,roots,res):
    q=Q(16,T*T);_,S=mass_for(T,roots,res)
    # Proposal only; choose conservative integer slope in multiples of 10.
    for slope in range(int(1/q)//10*10,0,-10):
        k=R//slope+1; r=slope*k
        estimate,i,L,U=proposal(roots,k,r,q,S)
        if estimate < -1 and S>=L:
            bound=ratio(k,r,q,S,L,U)
            if bound<1:
                return dict(slope=slope,threshold=k,boundary_r=r,known_node=i,L=str(L),U=str(U),S=str(S),tail_ratio_upper=str(bound),tail_ratio_display=float(bound),all_k=True)
    raise ValueError('no wedge')
def run(end):
    roots,res,old_replays=parent.inputs(); old=load('parent1251-results.json')
    if parent.compute(roots,res)!=old['band'] or old_replays!=old['contours']:raise ValueError('parent')
    if load('parent1251-checkpoint.json')['conditional_complete_height']!=76:raise ValueError('parent scope')
    previous=43110; replays=[]; bands=[]; new=[]
    for start in range(76,end,2):
        T=start+2; d=load(f'slab-{start}-{T}.json'); rr=check(d)
        if (d['start'],d['height'])!=(start,T) or not rr['conditional_complete']:raise ValueError('chain')
        replays.append(dict(start=start,end=T,**rr))
        for a,b in d['brackets']:
            row=dict(index=len(roots)+1,lower=a['t'],upper=b['t'],signs=[a['sign'],b['sign']]);roots.append(row);new.append(row)
        prev=Q(0)
        for row in roots:
            a,b=Q(row['lower']),Q(row['upper'])
            if not prev<a<b<T:raise ValueError('order')
            prev=b
        bb=band(T,previous,roots,res);bands.append(bb);previous=bb['r_max'];print(T,len(roots),previous,bb['tail_ratio_display'],flush=True)
    return dict(height=end,known_nodes=len(roots),contours=replays,bands=bands,wedge=wedge(end,previous,roots,res),new_brackets=new,conditional=True,universal='OPEN')
if __name__=='__main__':
    out=run(int(sys.argv[1]));Path('band-results.json').write_text(json.dumps(out,indent=2));print(out['wedge'])
