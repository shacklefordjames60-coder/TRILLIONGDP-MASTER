"""Separate libmpdec implementation of the analytic-strip trapezoid enclosure.
Shared analytic assumptions: even analytic eta kernel in |Im z|<=1/8,
strip trapezoid theorem and positive real eta product. No MPFR or mpmath.
Decimal transcendental functions are correctly rounded per Python Decimal contract.
"""
from decimal import Decimal as D
import decimal_base as B
from fractions import Fraction as Q
import math,json,zipfile,sys
from pathlib import Path
R=Path(__file__).resolve().parent; P=R.parent
lo,hi,mid=B.lo,B.hi,B.mid
for c in (lo,hi,mid):c.prec=95
Z=D(0);O=D(1);two=D(2);half=D('.5');delta=D('.125')

def atan(m):return B.atan_bounds(m,160)
a,b=atan(5);c,d=atan(239)
piL=B.qbound(16*a-4*d)[0];piH=B.qbound(16*b-4*c)[1]
sqL=lo.next_minus(mid.sqrt(D(23)));sqH=hi.next_plus(mid.sqrt(D(23)))
cL=lo.divide(lo.multiply(two,piL),sqH);cH=hi.divide(hi.multiply(two,piH),sqL)
# Alternating Taylor series for cos(1/8), exact rational bounds.
f=sum((Q((-1)**j,8**(2*j)*math.factorial(2*j)) for j in range(40)),Q(0));g=f+Q(1,8**80*math.factorial(80))
bL=lo.multiply(cL,B.qbound(f)[0]);bH=hi.multiply(cH,B.qbound(g)[1])
q0=B.exp_up(bL.copy_negate());q23=B.pwr(q0,23,hi)
C=B.exp_up(hi.add(hi.divide(q0,lo.subtract(O,q0)),hi.divide(q23,lo.subtract(O,q23))))

def env(u,k,h):
    e=hi.subtract(hi.multiply(u,half),lo.multiply(cL,B.exp_down(u)))
    return hi.multiply(hi.multiply(two,h),hi.multiply(B.exp_up(e),B.pwr(u,2*k,hi)))

def weight(u,h):
    ql=B.exp_down(hi.multiply(cH,B.exp_up(u)).copy_negate());qh=B.exp_up(lo.multiply(cL,B.exp_down(u)).copy_negate())
    terms=max(0,math.ceil(240/(float(cL)*math.exp(float(u))))-1)
    a,b=B.eta_bounds(ql,qh,terms)
    l=lo.multiply(lo.multiply(two,h),lo.multiply(B.exp_down(lo.multiply(u,half)),a))
    r=hi.multiply(hi.multiply(two,h),hi.multiply(B.exp_up(hi.multiply(u,half)),b))
    return l,r

def boundary(k,U):
    # Global cell upper bound for L1 strip boundary: each factor maximized
    # separately on a cell, then append a log-derivative tail bound.
    # Integral includes both positive and negative half-lines by evenness.
    n=256*int(U);step=D(1)/D(256);acc=Z
    for j in range(n):
        l=D(j)*step;r=D(j+1)*step
        e=hi.subtract(hi.multiply(r,half),lo.multiply(bL,B.exp_down(l)))
        zz=hi.add(hi.multiply(r,r),hi.multiply(delta,delta))
        acc=hi.add(acc,hi.multiply(hi.multiply(hi.multiply(two,C),step),hi.multiply(B.exp_up(e),B.pwr(zz,k,hi))))
    y=B.exp_down(U);rate=lo.subtract(lo.subtract(lo.multiply(bL,y),hi.divide(D(2*k),U)),half);assert rate>Z
    e=hi.subtract(hi.multiply(U,half),lo.multiply(bL,y));zz=hi.add(hi.multiply(U,U),hi.multiply(delta,delta))
    return hi.add(acc,hi.divide(hi.multiply(hi.multiply(two,C),hi.multiply(B.exp_up(e),B.pwr(zz,k,hi))),rate))

def enclose(k):
    U=D(14); G=512 if k<=100 else 2048 if k<=65542 else 8192
    h=D(1)/D(G); assert h*G==1
    cf=float(cL)
    # Approximate saddle and range proposal only. All omissions are checked below.
    def logf(u):return .5*u-cf*math.exp(u)+(2*k*math.log(u) if k and u>0 else (-math.inf if k else 0))
    if k:
        a,b=1e-8,14.
        for _ in range(60):
            s=(a+b)/2
            if .5-cf*math.exp(s)+2*k/s>0:a=s
            else:b=s
        s=(a+b)/2
    else:s=0.
    peak=logf(s)
    # retain all nodes with envelope within exp(-260) of proposed maximum
    l=s;r=s
    while l>0 and logf(l)>peak-260:l=max(0.,l-.01)
    while r<14 and logf(r)>peak-260:r=min(14.,r+.01)
    first=max(0,math.floor(l*G));last=min(14*G,math.ceil(r*G))
    accL=accH=Z; ref=Z
    for j in range(first,last+1):
        u=D(j)*h;a,b=weight(u,h)
        if j==0:a=lo.multiply(a,half);b=hi.multiply(b,half)
        a=lo.multiply(a,B.pwr(u,2*k,lo));b=hi.multiply(b,B.pwr(u,2*k,hi))
        accL=lo.add(accL,a);accH=hi.add(accH,b);ref=max(ref,a)
    assert ref>0
    # log envelope is strictly concave for k>=0 on u>0. Derivative tests
    # certify that omitted nodes are bounded by the retained endpoint envelope.
    omitted=Z
    if first:
        u=D(first)*h
        der=lo.add(lo.subtract(half,hi.multiply(cH,B.exp_up(u))),lo.divide(D(2*k),u));assert der>0
        omitted=hi.add(omitted,hi.multiply(D(first),env(u,k,h)))
    if last<14*G:
        u=D(last)*h
        der=hi.add(hi.subtract(half,lo.multiply(cL,B.exp_down(u))),hi.divide(D(2*k),u));assert der<0
        omitted=hi.add(omitted,hi.multiply(D(14*G-last),env(u,k,h)))
    assert omitted<lo.multiply(ref,D('1e-90'))
    # Infinite trapezoid remainder from monotone real envelope after U.
    y=B.exp_down(U);rate=lo.subtract(lo.subtract(lo.multiply(cL,y),hi.divide(D(2*k),U)),half);assert rate>0
    e=hi.subtract(hi.multiply(U,half),lo.multiply(cL,y))
    tail=hi.divide(hi.multiply(two,hi.multiply(B.exp_up(e),B.pwr(U,2*k,hi))),rate)
    factor=hi.divide(two,lo.subtract(B.exp_down(lo.divide(lo.multiply(lo.multiply(two,piL),delta),h)),O))
    disc=hi.multiply(factor,boundary(k,U))
    lower=lo.subtract(accL,disc); upper=hi.add(hi.add(hi.add(accH,omitted),tail),disc)
    assert lower>0
    width=hi.divide(hi.subtract(upper,lower),lower)
    return lower,upper,width,G,last-first+1

def main():
    samples=[('CMIE-M110259.zip','grid512.json','grid640.json',0),('CMIE-M110259.zip','grid512.json','grid640.json',100),('CMIE-M110259.zip','grid512.json','grid640.json',65542),('CMIE-M17000000.zip','batch02/window4096.json','batch02/window4608.json',1137922)]
    if len(sys.argv)>1:samples=[s for s in samples if s[-1]==int(sys.argv[1])]
    out=[]
    for file,p,q,k in samples:
        l,u,w,G,n=enclose(k);matches=[]
        with zipfile.ZipFile(P/file) as z:
            for name in (p,q):
                a=json.loads(z.read(file[:-4]+'/'+name));x,y=a['moments'][k-a.get('start_moment',0)]
                # Outward conversions; strict overlap against inward converted archived endpoints.
                assert l<=B.dy_bound(y,lo) and B.dy_bound(x,hi)<=u,(k,name)
                matches.append(a['grid'])
        rec={'moment':k,'grid':G,'retained_nodes':n,'lower':str(l),'upper':str(u),'relative_width_upper':str(w),'overlapping_archive_grids':matches};out.append(rec)
        print(k,G,n,w,matches,flush=True)
    (R/('narrow-decimal'+('-'+sys.argv[1] if len(sys.argv)>1 else '')+'.json')).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
