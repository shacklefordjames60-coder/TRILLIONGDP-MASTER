"""Exact quadratic segment-kernel certificate (JS-SKC). Inherited Xi premises."""
from pathlib import Path
from fractions import Fraction as Q
import json
R=Path(__file__).resolve().parent.parent; E=R/'evidence'
P=R.parent/'cert4000000001/evidence'; B=16384; N=11000; kap=Q(225,224)
def ec(x):
    a,b=x.numerator,x.denominator; d=a.bit_length()-b.bit_length()
    return d+(a>(b<<d) if d>=0 else (a<<(-d))>b)
def minimum(a,b,c):
    vals=[c,a+b+c]
    if a>0 and -2*a<b<0: vals.append(c-b*b/(4*a))
    return min(vals)
def feasible(x,y,dx,dy,v):
    # v*|s|^2-|s-kap|^2 >= 0 on t in [0,1].
    a=(v-1)*(dx*dx+dy*dy)
    b=2*(v-1)*(x*dx+y*dy)+2*kap*dx
    c=(v-1)*(x*x+y*y)+2*kap*x-kap*kap
    return minimum(a,b,c)>=0
def bound(x,y,u,v):
    dx=u-x;dy=v-y;dn=dx*dx+dy*dy
    assert dn>0
    t=max(Q(0),min(Q(1),-(x*dx+y*dy)/dn)); lo=(x+t*dx)**2+(y+t*dy)**2
    hi=max(x*x+y*y,u*u+v*v);assert lo>0
    n=kap*kap-2*kap*min(x,u); upper=1+n/(lo if n>=0 else hi)
    lower=Q(0); assert upper>0 and feasible(x,y,dx,dy,upper)
    for _ in range(32):
        mid=(lower+upper)/2
        if feasible(x,y,dx,dy,mid):upper=mid
        else:lower=mid
    assert feasible(x,y,dx,dy,upper)
    for t in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
        z=x+t*dx; w=y+t*dy
        assert ((z-kap)**2+w*w)/(z*z+w*w)<=upper
    return upper
base=json.loads((P/'large_polygon_bounds.json').read_text());assert base['precision']==B
rows=[]; improved=0; max_gain=0
for item in base['bands']:
    x,u=map(Q,item['x']);y,v=map(Q,item['y']); k=ec(bound(x,y,u,v)**112)
    assert k<=item['k']; improved+=k<item['k']; max_gain=max(max_gain,item['k']-k)
    rows.append(dict(item,k=k,old_k=item['k']))
# finite recurrence residual: N P(0) 2^-B / (L-e1).
p0=Q(int((E/'p16384.txt').open().readline(),16),1<<B);L=Q(1,1<<208);e=Q(1,1<<9724);assert L>e>0
res=ec(N*p0*Q(1,1<<B)/(L-e))
header='static const int bands[][3] = {\n'+''.join(' {%d,%d,%d},\n'%(x['logerror'],x['j'],x['k']) for x in sorted(rows,key=lambda a:a['j']))+'};\n#define NB %d\n#define RES %d\n'%(len(rows),res)
(R/'source/segment_kernel_bounds.h').write_text(header)
out=dict(terms=N,bands=len(rows),improved_bands=improved,max_gain_units_1_over_224=max_gain,exact_sample_checks=5*len(rows),residual_error=res,classification='CONDITIONAL_INHERITED_XI_PREMISES',rows=rows)
(E/'segment_kernel_bounds.json').write_text(json.dumps(out,indent=2)+'\n');print({k:v for k,v in out.items() if k!='rows'})
