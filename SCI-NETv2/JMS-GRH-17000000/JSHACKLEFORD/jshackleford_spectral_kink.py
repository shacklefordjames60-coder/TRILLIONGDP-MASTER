"""JS-SKM exact rational synthetic regression; no actual zeta zeros evaluated."""
from fractions import Fraction as Q
import json
counts = dict(geometry=0, endpoint_slopes=0, curvature=0, logarithm_boxes=0, single_kink=0, grouped_kink=0, rational_concavity_violation=0)

def fbox(x,y,h,N=32):
    if h>=y or h==0: return Q(0),Q(0)
    assert 0<h<y
    v=4*h*(y-h)/(x*x+y*y)
    assert 0<v<=Q(1,5)
    lo=sum((v**k/Q(2*k) for k in range(1,N+1)),Q(0))
    return lo,lo+v**(N+1)/(2*(N+1)*(1-v))

def fprime(x,y,h):
    return -2*(2*h-y)/(x*x+(2*h-y)**2)
def jump(x,y): return 2*y/(x*x+y*y)
def second_box(nodes,h,e):
    a=[fbox(x,y,h-e) for x,y in nodes]; b=[fbox(x,y,h) for x,y in nodes]; c=[fbox(x,y,h+e) for x,y in nodes]
    counts['logarithm_boxes']+=3*len(nodes)
    return (sum(l for l,u in a+c)-2*sum(u for l,u in b))/e,(sum(u for l,u in a+c)-2*sum(l for l,u in b))/e

for x in map(Q,[1,2,5,10,100]):
    for r in (Q(1,2),Q(1,3),Q(1,10),Q(1,100),Q(1,10000)):
        y=x*r; a=jump(x,y)
        assert fprime(x,y,0)==a and fprime(x,y,y)==-a; counts['endpoint_slopes']+=2
        for k in range(21):
            h=y*Q(k,20); w=2*h-y
            curv=4*(x*x-w*w)/(x*x+w*w)**2
            assert 1/x**2<=curv<=4/x**2; counts['curvature']+=1
        for k in range(2,10):
            e=y/2**k
            lo,hi=second_box([(x,y)],y,e)
            assert a-2*e/x**2<=lo<=hi<=a
            counts['single_kink']+=1
            assert lo>0; counts['rational_concavity_violation']+=1
# Mixed groups include repeated heights, nodes active throughout the probe, and inactive nodes.
for scale in map(Q,[1,2,5,10,100]):
    for r in (Q(1,2),Q(1,3),Q(1,10),Q(1,100),Q(1,10000)):
        h=scale*r
        nodes=[(2*h,h),(3*h,h),(6*h,3*h/2),(2*h,h/2),(5*h,2*h)]
        a=sum(jump(x,y) for x,y in nodes if y==h)
        M=sum(4/x**2 for x,y in nodes if y>=h)
        for k in range(4,12):
            e=h/2**k
            lo,hi=second_box(nodes,h,e)
            assert a-M*e<=lo<=hi<=a
            counts['grouped_kink']+=1
            assert lo>0; counts['rational_concavity_violation']+=1
for T in (2,3,10,100,10**6,10**12,10**20):
    A=Q(T*T)+Q(1,4)-Q(1,4*T*T)
    x=32*A/(A*A+1); y=32/(A*A+1)
    assert x>=2*y and jump(x,y)==Q(1,16); counts['geometry']+=1
print(json.dumps(dict(classification='SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION',counts=counts,passed=sum(counts.values())),indent=2))
