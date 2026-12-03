"""M0.231 bounded contour development fixture, not certification."""
import json
from fractions import Fraction as Q
from functools import lru_cache
from verify import iv, C, midpoint_weight, tail, audit

def I(q):
    q=Q(q); return iv.mpf(q.numerator)/q.denominator

def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def distance2(a,b):
    d=sub(b,a); n=dot(d,d)
    if not n or dot(a,d)>=0: return dot(a,a)
    if dot(b,d)<=0: return dot(b,b)
    return cross(a,b)**2/n

def winding(poly):
    total=0
    for a,b in zip(poly,poly[1:]+poly[:1]):
        if distance2(a,b)==0: raise ValueError('polygon hits origin')
        if a[1]<=0<b[1] and cross(a,b)>0: total+=1
        if b[1]<=0<a[1] and cross(a,b)<0: total-=1
    return total

class Evaluator:
    def __init__(self,n=512):
        if n<2 or n%2: raise ValueError('even quadrature count required')
        h=iv.mpf(4)/n; self.nodes=[]
        for j in range(n+1):
            u=h*j; factor=1 if j in (0,n) else 4 if j%2 else 2
            self.nodes.append((u,h*factor/3*midpoint_weight(u)))
        # Simpson fourth derivative via Cauchy radius 1/2, |t|<6.1.
        r=iv.mpf('0.5'); err=iv.mpf(0); m2=iv.mpf(0)
        for j in range(0,n,2):
            u=iv.mpf([(h*j).a,(h*(j+2)).b]); q=iv.exp(-C*iv.exp(u-r)*iv.cos(r))
            bound=2*iv.exp((u+r)/2)*q/(1-q)**2*iv.exp(u/2+iv.mpf('6.1')*r)
            err+=h**5/90*24/r**4*bound.b
            m2+=2*h*(2*iv.exp(u-C*iv.exp(u))*u*u).b
        self.err=(err+tail(0,'0.5')).b; self.m2=(m2+tail(2,'0.5')).b
    @lru_cache(maxsize=None)
    def value(self,x,y):
        if not (0<=x<=6 and abs(y)<=Q(1,2)): raise ValueError('outside rectangle')
        if y<0:
            p,e=self.value(x,-y); return (p[0],-p[1]),e
        x,y=I(x),I(y); re=iv.mpf(0); im=iv.mpf(0)
        for u,w in self.nodes:
            v=y*u; ep=iv.exp(v); en=iv.exp(-v)
            re+=w*iv.cos(x*u)*(ep+en)/2
            im-=w*iv.sin(x*u)*(ep-en)/2
        # Floating approximation merely selects an exact rational vertex; check its error.
        p=tuple(Q(round(float(z.mid)*10**12),10**12) for z in (re,im))
        e=(abs(re-I(p[0]))+abs(im-I(p[1]))+self.err).b
        return p,e

def run(n=512, subdivisions=16, disk_steps=4096):
    if not isinstance(subdivisions,int) or subdivisions<1: raise ValueError('positive subdivisions')
    ev=Evaluator(n); s=subdivisions
    corners=[(Q(0),Q(-1,2)),(Q(6),Q(-1,2)),(Q(6),Q(1,2)),(Q(0),Q(1,2))]
    nodes=[]
    for a,b in zip(corners,corners[1:]+corners[:1]):
        d=sub(b,a); count=int((abs(d[0])+abs(d[1]))*s)
        nodes.extend((a[0]+d[0]*Q(j,count),a[1]+d[1]*Q(j,count)) for j in range(count))
    values=[ev.value(*p) for p in nodes]; poly=[p for p,e in values]
    records=[]; failures=0
    for j,(a,b) in enumerate(zip(nodes,nodes[1:]+nodes[:1])):
        k=(j+1)%len(nodes); d=sub(b,a); d2=dot(d,d)
        e=(values[j][1]+values[k][1]+ev.m2*I(d2)/8).b
        dist=distance2(poly[j],poly[k]); margin=I(dist)-e*e
        passed=bool(margin.a>0); failures+=not passed
        records.append({'node':[str(x) for x in a],'image_vertex':[str(x) for x in poly[j]],'endpoint_error_upper':str(values[j][1]),'chord_error_upper':str(e),'squared_distance':str(dist),'pass':passed})
    count=winding(poly) if failures==0 else None
    disk=audit(disk_steps)
    contained=Q(0)<Q(disk['center'])-Q(disk['radius']) and Q(disk['center'])+Q(disk['radius'])<6 and Q(disk['radius'])<Q(1,2)
    complete=count==1 and disk['rouche_pass'] and contained
    return {'classification':'CONDITIONAL_INTERVAL_DEVELOPMENT_NOT_CERTIFIED','region_t':{'re':['0','6'],'im':['-0.5','0.5']},'quadrature_subintervals':n,'contour_segments':len(nodes),'contour_failed_segments':failures,'simpson_error_upper':str(ev.err),'second_derivative_upper':str(ev.m2),'winding_number':count,'disk':disk,'disk_contained':contained,'region_complete_conditional':complete,'negative_ordinate_by_evenness':complete,'certified_artifacts':0,'approved_gates':0,'universal_hecke_grh':'NOT_ESTABLISHED','segments':records}

if __name__=='__main__': print(json.dumps(run(),indent=2))
