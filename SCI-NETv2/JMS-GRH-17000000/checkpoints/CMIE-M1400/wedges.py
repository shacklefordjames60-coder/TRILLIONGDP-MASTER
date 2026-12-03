"""Additional exact unbounded wedge certificates; proposals only use floating point."""
from fractions import Fraction as Q
from pathlib import Path
import json
import band1400 as b

def run():
    r=b.load('band-results.json');roots,res,_=b.parent.inputs();roots+=r['new_brackets'];T=r['height'];R=r['bands'][-1]['r_max'];q=Q(16,T*T);_,S=b.mass_for(T,roots,res)
    out=[]
    for slope,k,cap in [(490,R//490+1,None),(600,12000,Q(1999,2000)),(610,70000,Q(9999,10000))]:
        _,i,L,U=b.proposal(roots,k,slope*k,q,S)
        if not q<L<=U<1 or S<L:raise ValueError('scope')
        v=min(q,Q(1)/(b.C*(1+slope)))
        if cap is None:
            rr=b.ratio(k,slope*k,q,S,L,U)
        else:
            base=v/L*((1-b.C*v)/(1-U))**slope
            if not base<=cap<1:raise ValueError('base')
            rr=(S/L*cap**k*b.ROUND).__ceil__()/Q(b.ROUND)
        if rr>=1:raise ValueError('ratio')
        out.append(dict(slope=slope,threshold=k,all_k=slope*(k-1)<=R,known_node=i,L=str(L),U=str(U),mass_bound=str(S),base_upper=str(cap) if cap else None,ratio_upper=str(rr),ratio_display=float(rr)))
    return out
if __name__=='__main__':
    r=run();Path('wedge-results.json').write_text(json.dumps(r,indent=2));print(r)
