"""Extend M0.1400 with one new contour, exact band/wedge and complementary far-order lemma."""
from pathlib import Path
from fractions import Fraction as Q
import json,math,sys
import band1400 as b
from replay import check
from asymptotic1501 import certificate,max_k
sys.set_int_max_str_digits(0)
def run():
    old=b.load('parent1400-band.json'); cp=b.load('parent1400-checkpoint.json')
    if (old['height'],old['known_nodes'],old['bands'][-1]['r_max'])!=(100,106,98592):raise ValueError('parent')
    if (cp['conditional_complete_height'],cp['positive_simple_zeros'])!=(100,106):raise ValueError('parent checkpoint')
    roots,res,_=b.parent.inputs();roots+=old['new_brackets']
    T=100;replays=[]
    for end in (102,104,106,108):
        p=Path(f'slab-{T}-{end}.json')
        if not p.exists():break
        data=b.load(p); rr=check(data)
        if (data['start'],data['height'])!=(T,end) or not rr['conditional_complete']:raise ValueError('slab')
        replays.append(dict(start=T,end=end,**rr))
        for a,z in data['brackets']:roots.append(dict(index=len(roots)+1,lower=a['t'],upper=z['t'],signs=[a['sign'],z['sign']]))
        T=end
    if T==100:raise ValueError('no new contour')
    prev=Q(0)
    for row in roots:
        lo,hi=Q(row['lower']),Q(row['upper'])
        if not prev<lo<hi<T:raise ValueError('root order')
        prev=hi
    # All slabs are a single contiguous chain; can extend directly from R_prev.
    band=b.band(T,98592,roots,res)
    q=Q(16,T*T); mass,S=b.mass_for(T,roots,res)
    R=band['r_max'];w=b.wedge(T,R,roots,res)
    # Optimize the exact damping constant at the new height. All proposal math is non-authoritative.
    C=Q(99995,100000)
    margin=2*(1-Q(1,2*T*T)-C)-(1-C*C)*q
    if margin<0:raise ValueError('damping')
    # A closed-form sufficient threshold uses (1-d)^k <= exp(-dk) <= 2^-floor(dk), no giant powers.
    wedges=[]
    for slope in (610,620,625,630,635,640,645):
        v=min(q,1/(C*(slope+1)))
        props=[]
        for i,row in enumerate(roots,1):
            L,U=b.node(row)
            if q<L<=U<1:
                est=math.log(float(v/L))+slope*math.log(float((1-C*v)/(1-U)))
                props.append((est,i,L,U))
        _,i,L,U=min(props)
        A=v/L*((1-C*v)/(1-U))**slope
        # Upward grid rounding is part of certificate.
        cap=Q((A*10**9).__ceil__(),10**9)
        if not 0<cap<1:
            wedges.append(dict(slope=slope,status='INCONCLUSIVE',base_upper=str(cap),known_node=i));continue
        h=0
        while S/L>=2**h:h+=1
        k0=(Q(h)/(1-cap)).__ceil__()
        assert (1-cap)*k0>=h and S/L<2**h
        wedges.append(dict(slope=slope,status='CONDITIONAL_PASS',base_upper=str(cap),known_node=i,L=str(L),U=str(U),k_min=k0,dyadic_exponent=h,all_k= slope*(k0-1)<=R))
    far=[]
    for r in (10**8,10**9,10**12,10**15,10**18,10**24):
        k=max_k(r,T)
        if k is not None:far.append(certificate(k,r,T))
    out=dict(height=T,known_nodes=len(roots),contours=replays,band=band,all_index_wedge=w,refined_damping=dict(C=str(C),margin=str(margin)),asymptotic_wedges=wedges,far_order_examples=far,far_order_threshold='NOT_NUMERICALLY_QUALIFIED',new_brackets=roots[106:],mass_upper=str(mass),mass_display=float(mass),conservative_mass=str(S),universal='OPEN',independent_gates=0)
    return out
if __name__=='__main__':
    r=run();Path('m1501-results.json').write_text(json.dumps(r,indent=2)); print('height',r['height'],'nodes',r['known_nodes'],'band',r['band']['r_max'],'ratio',r['band']['tail_ratio_display'],'mass',r['mass_display'],'wedge',r['all_index_wedge']['slope']);print(r['asymptotic_wedges']);print([(x['r'],x['k']) for x in r['far_order_examples']])
