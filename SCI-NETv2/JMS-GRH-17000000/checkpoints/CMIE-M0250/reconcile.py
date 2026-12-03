"""Development-only evidence reconciliation and sign bracket refinement."""
from base import I,Q,Evaluator
from shifted import Shifted
from recordcheck import check_region,load
import json

def en(e,t,y=Q(0)):
    return tuple(v+I(-e.err,e.err) for v in e.value(t,y))
def sign(v): return 1 if v.lo>0 else -1 if v.hi<0 else 0
def overlap(a,b): return a.lo<=b.hi and b.lo<=a.hi
def refine(e,a,b,steps=14):
    a,b=Q(a),Q(b); sa=sign(en(e,a)[0]); sb=sign(en(e,b)[0]);
    if sa*sb!=-1: raise ValueError('invalid initial bracket')
    for _ in range(steps):
        m=(a+b)/2; sm=sign(en(e,m)[0]);
        if not sm: break
        if sm==sa: a=m
        else: b=m
    return {'a':str(a),'b':str(b),'width':str(b-a),'endpoint_signs':[sa,sb],'endpoint_enclosures':[[v.lo,v.hi] for v in (en(e,a)[0],en(e,b)[0])]}
def run():
    e=Shifted(18); b=Evaluator(16); checks=[]
    for t in range(17):
        for y in (Q(0),Q(1,4),Q(1,2)):
            ar,ai=en(b,Q(t),y); f=(I(Q(t,2))).exp(); c=I(y/2).trig('cos'); s=I(y/2).trig('sin'); ar,ai=f*(ar*c-ai*s),f*(ar*s+ai*c)
            br,bi=en(e,Q(t),y); checks.append({'t':t,'imaginary_part':str(y),'overlap':overlap(ar,br) and overlap(ai,bi)})
    r=load('shifted-T18.json'); chk=check_region(r); br=[refine(e,*v) for v in r['real_brackets']]
    if not chk['conditional_complete'] or not all(x['overlap'] for x in checks): raise ValueError('reconciliation failed')
    return {'overlap_checks':checks,'refined_brackets':br,'record_check':chk,'classification':'CONDITIONAL_DEVELOPMENT_NOT_CERTIFIED'}
if __name__=='__main__': print(json.dumps(run(),indent=2))
