"""Exact rational certificates for residual resolvent polynomial approximation.
Conditional on the height-32 strip geometry, total absolute mass < 7/5,
and N matching moments of the residual finite model.
"""
from fractions import Fraction as Q
from math import isqrt
import json
RHO=Q(4,3)
A=(RHO+1/RHO)/2; B=(RHO-1/RHO)/2
ELLIPSE_MARGIN=1-1/A**2-Q(1,16)**2/B**2

def lower_w(a,bits=80):
    a=Q(a)
    if a<=1:raise ValueError('outside Chebyshev interval required')
    x=a*a-1; scale=1<<bits
    return a+Q(isqrt((x*scale**2).__floor__()),scale)

def disk_bound(U,N):
    U=Q(U)
    if not 0<U<64 or N<1:raise ValueError('scope')
    a=128/U-1; w=lower_w(a)
    if w<=RHO:raise ValueError('pole outside enclosing ellipse required')
    return Q(7,5)*(RHO**N+RHO**(-N))/((1-U/64)*(w**N-w**(-N)))

def geometric(U,N):
    U=Q(U); c=Q(32,4095); q=c*U/(1-c*U)
    if not 0<q<1:raise ValueError('scope')
    return Q(7,5)*q**N/((1-c*U)*(1-q))

def negative_real_bound(V,N):
    V=Q(V)
    if V<=0 or N<1:raise ValueError('scope')
    # Re(y)>0 => |1+Vy/64|>=1, including finite model.
    w=lower_w(1+128/V)
    if w<=RHO:raise ValueError('pole outside enclosing ellipse required')
    return Q(7,5)*(RHO**N+RHO**(-N))/(w**N-w**(-N))

def T(n,x):
    a,b=Q(1),Q(x)
    for _ in range(n):a,b=b,2*x*b-a
    return a

def run(N):
    rows=[]
    for u in (8,16,32,48,56,60):
        try:
            a,b=disk_bound(u,N),geometric(u,N)
            rows.append({'radius':u,'chebyshev_upper':str(a),'geometric_upper':str(b),'display':float(a),'geometric_display':float(b),'improvement_factor':float(b/a)})
        except ValueError as e:rows.append({'radius':u,'status':'OUT_OF_SCOPE','reason':str(e)})
    neg=[]
    for v in (16,64,128,256,512):
        try:
            a=negative_real_bound(v,N);neg.append({'u':-v,'upper':str(a),'display':float(a)})
        except ValueError as e:neg.append({'u':-v,'status':'OUT_OF_SCOPE','reason':str(e)})
    return {'N':N,'ellipse_margin':str(ELLIPSE_MARGIN),'disk':rows,'negative_real':neg,'universal':'OPEN'}
if __name__=='__main__':
    import sys
    print(json.dumps(run(int(sys.argv[1])),indent=2))
