"""JS-DCR synthetic exact rational tests, not actual Xi zero verification."""
from fractions import Fraction as Q
import json
counts={k:0 for k in ('curvature_envelope','third_derivative_envelope','log_series_witness','residue_geometry','kernel_integrals')}

def fbox(x,y,h,N=24):
    v=4*h*(y-h)/(x*x+y*y)
    assert 0<=v<1
    s=sum((v**k/Q(2*k) for k in range(1,N+1)),Q(0))
    return s,s+v**(N+1)/(2*(N+1)*(1-v))
for x in map(Q,[1,2,5,10,100]):
    for r in (Q(1,2),Q(1,3),Q(1,10),Q(1,100),Q(1,10000)):
        y=x*r
        c=(x*x-y*y)/(x*x+y*y)**2
        assert c>=Q(12,25)/x**2; counts['residue_geometry']+=1
        for k in range(21):
            t=y*Q(k,20); w=2*t-y
            a=4*(x*x-w*w)/(x*x+w*w)**2
            assert 1/x**2<=a<=4/x**2;counts['curvature_envelope']+=1
            b=16*w*(3*x*x-w*w)/(x*x+w*w)**3
            assert abs(b)<=48*y/x**4;counts['third_derivative_envelope']+=1
        for k in range(1,9):
            h=y/2**k
            a,b=fbox(x,y,h/2);d,e=fbox(x,y,h)
            lo,hi=(2*a-e)/h**2,(2*b-d)/h**2
            err=6*y*h/x**4
            assert c-err<=lo<=hi<=c+err;counts['log_series_witness']+=1
            # integrals of the triangular kernel over the two half intervals
            m=h/2
            mass=(m*m/2+(h*h/2-h*m+m*m/2))/h**2
            moment=(m**3/3+h*(h*h-m*m)/2-(h**3-m**3)/3)/h**2
            assert mass==Q(1,4) and moment==h/8;counts['kernel_integrals']+=1
print(json.dumps({'classification':'SYNTHETIC_RATIONAL_LOG_ENCLOSURES_NOT_XI_ZERO_VERIFICATION','counts':counts,'passed':sum(counts.values())},indent=2))
