"""Exact directed residual moments after removing 31 positive real nodes."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
import improved_operator as op
sys.set_int_max_str_digits(0)
S=1<<1024

def rnd(a,b):return Q((a*S).__floor__(),S),Q((b*S).__ceil__(),S)
def build(full,old,new,count=40):
    if full['scale']!=32 or len(old['rows'])!=22 or len(new['rows'])!=9:raise ValueError('scope')
    rows=old['rows']+new['rows'];roots=[];last=Q(0)
    for j,row in enumerate(rows,1):
        l,u=Q(row['lower']),Q(row['upper']);sg=[]
        for a,b in row['enclosures']:
            a,b=Q(a),Q(b)
            if a>b:raise ValueError('enclosure')
            sg.append(1 if a>0 else -1 if b<0 else 0)
        if not last<l<u<40 or sg!=row['signs'] or sg[0]*sg[1]!=-1:raise ValueError('invalid root')
        last=u;roots.append(rnd(16/u**2,16/l**2))
    h=[]
    for k,(a,b) in enumerate(full['scaled_power_sums'][:count]):
        a,b=Q(a)*50**k/2,Q(b)*50**k/2
        h.append(rnd(a-sum(u**(k+1)*100**k for l,u in roots),b-sum(l**(k+1)*100**k for l,u in roots)))
    # For unknown nodes Re x>0; |x|/Re x <= 6401/6399.
    mass=h[0][1]*Q(6401,6399)
    return h,mass

def run():
    full,old,new=[json.loads(Path(p).read_text()) for p in ('fresh-320.json','deep-brackets.json','new-brackets.json')]
    h,mass=build(full,old,new);out={'scale':'y=100x, weight x','known_removed':31,'moments':[list(map(str,r)) for r in h],'mass_upper':str(mass),'mass_display':float(mass),'conditional':True,'results':[]}
    for m in (6,8,10,12,14,16,20):
        for kind in ('H0','H1','H0-H1'):
            try:r=op.verify(h,kind,op.propose(h,m,kind))
            except (ValueError,ZeroDivisionError) as e:r={'rank':m,'kind':kind,'conditional_pass':False,'reason':str(e)}
            out['results'].append(r);print(m,kind,r['conditional_pass'],r.get('minimum_margin'),flush=True)
    Path('residual40-results.json').write_text(json.dumps(out,indent=2));return out
if __name__=='__main__':run()
