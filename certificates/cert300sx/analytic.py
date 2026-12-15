"""JShackleford piecewise theorem router and anchored weighted prime-count enclosure.
External finite theorems are premises; no full RH or new zero test.
"""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
import json
A=10**18; B=10**19; Z=3*10**23; H=3*10**12
P={A:24739954287740860,B:234057667276344607,10**20:2220819602560918840,10**22:201467286689315906290,10**23:1925320391606803968923}
S=10**36; N=440

def fl(x):return x.numerator//x.denominator
def ce(x):return -fl(-x)
def quant(l,u):return F(fl(l*S),S),F(ce(u*S),S)
def unit(t):
    z=(t-1)/(t+1);assert 0<=z<=F(1,3)
    s=2*sum((z**(2*j+1)/(2*j+1) for j in range(44)),F(0))
    return s,s+2*z**89/(89*(1-z*z))
l2=unit(F(2))
@lru_cache(None)
def log(t):
    t=F(t); k=0
    while t>=2:t/=2;k+=1
    assert t>=1
    l,u=unit(t);return quant(l+k*l2[0],u+k*l2[1])
def roots(x):
    r=isqrt(x);return r,r+(r*r<x)
# Machin identity, directed alternating arctan sums (even number of terms).
def atan_inv(q):
    n=40; l=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0))
    return l,l+F(1,(2*n+1)*q**(2*n+1))
a,b=atan_inv(5);c,d=atan_inv(239);pl,pu=quant(16*a-4*d,16*b-4*c)
assert F(333,106)<pl<pu<F(22,7)
# Validate condition over [A,Z]; x/log(x) increases for x>e.
lz,uz=log(Z)
assert F(492,100)**2*Z/lz<H**2 and Z<=2169*10**22
# The sharp regime [A,B] uses Buethe 2018; beyond B use Johnston 2022 Prop. 3.1.
ratio1=F(752,100)*pu/log(A)[0]**2
ratio2=1-3/uz
assert ratio1<F(14,1000) and ratio2<F(945,1000)
# Euler constant and positive Ei series. Quantize directed log arguments only.
n=100000; lo=sum(S//k for k in range(1,n+1));hi=sum((S+k-1)//k for k in range(1,n+1))
l,u=log(n);gl=F(lo,S)-u-F(1,n);gu=F(hi,S)-l

def series(t):
    assert 0<t<56
    term=F(1);s=F(0)
    for k in range(1,N+1):term=term*t/k;s+=term/k
    nxt=term*t/(N+1)**2
    return s,s+nxt/(1-t/(N+2))
@lru_cache(None)
def li(x):
    l,u=log(x)
    return quant(gl+log(l)[0]+series(l)[0],gu+log(u)[1]+series(u)[1])
# Weighted correction and calibration from exact published anchor counts.
p=json.load(open('powers.json')); X=p['endpoints']; assert X==[B,10**22,3*10**22,10**23,Z]
W={x:sum((F(r['counts'][i],r['k']) for r in p['rows']),F(0)) for i,x in enumerate(X)}
ap=json.load(open('anchor_powers.json'));assert ap['endpoint']==A
W[A]=sum((F(r['count'],r['k']) for r in ap['counts']),F(0))
def integers(l,u):return [fl(l)+1,ce(u)-1]
def inter(a,b):return [max(a[0],b[0]),min(a[1],b[1])]
def width(a):return a[1]-a[0]+1
al,au=li(A);bl,bu=li(B); ar,as_=roots(A);br,bs=roots(B)
la,ua=log(A);lb,ub=log(B)
D=F(P[B]-P[A])+W[B]-W[A]
# D - (li(B)-li(A)) = E(B)/log B - E(A)/log A + integral.
anchor_uncertainty=F(94,100)*as_/la+F(188,100)*(bs-ar)/la**2
old_anchor=F(94,100)*bs/lb
cal_lo=max(-old_anchor,D-bu+al-anchor_uncertainty)
cal_hi=min(old_anchor,D-bl+au+anchor_uncertainty)
assert cal_lo<=cal_hi
# Partial-RH weighted error integral; monotonic factor upper bounded by endpoint.
# Calibrated E(B)/log B interval enters with a minus sign.
# JS-PWI-001: monotone right-endpoint enclosure, exact sqrt integration on 128 panels.
@lru_cache(None)
def partition_radius(a,b):
    assert B<=a<=b
    total=F(0)
    for i in range(128):
        l=a+(b-a)*i//128; r=a+(b-a)*(i+1)//128
        rl=roots(l)[0]; ru=roots(r)[1]
        u=log(r)[1]
        upper=(1-3/u)*2*(ru-rl)/(8*pl)
        total+=quant(upper,upper)[1]
    return total
# JS-CMI-001: f(v)=1-3/(2 log v) is increasing and concave for v>1.
# In v=sqrt(t) coordinates Jensen bounds the integral by panel length times midpoint value.
@lru_cache(None)
def midpoint_radius(a,b):
    assert B<=a<=b
    total=F(0)
    for i in range(128):
        l=a+(b-a)*i//128; r=a+(b-a)*(i+1)//128
        ll,lu=roots(l);rl,ru=roots(r)
        m=F(lu+ru,2)
        u=2*log(m)[1]
        total+=quant((1-3/u)*2*(ru-ll)/(8*pl),(1-3/u)*2*(ru-ll)/(8*pl))[1]
    return min(total,partition_radius(a,b))
# JS-ELB-001: elementary-logarithmic-integral exact majorant in sqrt coordinates.
@lru_cache(None)
def exact_radius(a,b):
    assert B<=a<=b
    if a==b:return F(0)
    l=roots(a)[0]; r=roots(b)[1]
    # f(v)>0 in this range. Enlarge domain, subtract LOWER bound on li(r)-li(l).
    ll,lu=li(l);rl,ru=li(r)
    v=(F(r-l)-F(3,2)*(rl-lu))/(4*pl)
    assert v>0
    return quant(v,v)[1]
# Calibrate e(x)=E(x)/log(x) at exact reference endpoints from the same B anchor.
def calibrated_anchor(x):
    l,u=li(x); c=F(P[x]-P[B])+W[x]-W[B]
    rad=exact_radius(B,x)
    loc=F(roots(x)[1])*(log(x)[1]-3)/(8*pl)
    return max(-loc,c-u+bl+cal_lo-rad), min(loc,c-l+bu+cal_hi+rad)
anchors={x:calibrated_anchor(x) for x in [10**22,10**23]}
assert all(l<=u for l,u in anchors.values())
records=[]
for x in X:
    l,u=li(x);assert u-l<F(1,10000)
    ll,uu=log(x);rl,ru=roots(x)
    radius=F(ru)*uu/(8*pl)
    direct=integers(l-radius,u+radius)
    weighted=integers(l-W[x]-radius,u-W[x]+radius)
    base=inter(direct,weighted)
    rec={'x':x,'li_integer_outward':[fl(l),ce(u)],'li_width_upper_display':float(u-l),'weighted_power_correction':str(W[x]),'base_intersection':base,'base_candidates':width(base)}
    if x>B:
        local=F(ru)*(uu-3)/(8*pl)
        integral=(1-3/uu)*2*(ru-br)/(8*pl)
        center=F(P[B])+W[B]-W[x]
        old=integers(center+l-bu-local-integral-old_anchor,center+u-bl+local+integral+old_anchor)
        calibrated=integers(center+l-bu-local-integral-cal_hi,center+u-bl+local+integral-cal_lo)
        old_best=inter(base,old);best=inter(old_best,calibrated)
        assert 0<width(best)<=width(old_best)
        rec.update({'inherited_method_enclosure':old_best,'inherited_method_candidates':width(old_best),'calibrated_enclosure':best,'calibrated_candidates':width(best),'candidate_reduction_from_base':width(base)-width(best),'new_reduction_from_inherited_method':width(old_best)-width(best)})
        # Forward bridge from B, with partitioned integral majorant.
        right=partition_radius(B,x) if x==Z else integral
        mid=midpoint_radius(B,x) if x==Z else right
        tight=exact_radius(B,x)
        assert tight<=mid<=right<=integral
        refined=inter(best,integers(center+l-bu-local-tight-cal_hi,center+u-bl+local+tight-cal_lo))
        before_bridge=refined[:]
        # Two separately calibrated reference anchors; use only other endpoints for enclosure validation.
        for y,(elo,ehi) in anchors.items():
            if y==x:continue
            yl,yu=li(y); cc=F(P[y])+W[y]-W[x]
            jr=exact_radius(min(x,y),max(x,y))
            refined=inter(refined,integers(cc+l-yu-local-jr-ehi,cc+u-yl+local+jr-elo))
        assert 0<width(refined)<=width(best)
        rec.update({'partition_radius_upper':ce(tight),'right_endpoint_radius_upper':ce(right),'midpoint_savings_lower':fl(right-mid),'exact_primitive_savings_lower':fl(mid-tight),'midpoint_radius_upper':ce(mid),'coarse_radius_upper':ce(integral),'partitioned_enclosure':before_bridge,'partitioned_candidates':width(before_bridge),'two_anchor_enclosure':refined,'two_anchor_candidates':width(refined),'additional_reduction':width(best)-width(refined)})
        best=refined
    else:best=inter(base,integers(l-W[x]-F(ru)/ll,u-W[x]+F(ru)/ll))
    if x in P:
        assert best[0]<=P[x]<=best[1]
        rec['published_exact_count']=P[x];rec['li_minus_pi_integer_outward']=[fl(l-P[x]),ce(u-P[x])]
    records.append(rec)
# Finite Mellin bridge with exact primitives. For delta>0, integrate e^(-delta*u)(u^2-3u), u=log t.
# The primitive at the lower endpoint minus the upper endpoint has polynomial factor F_delta(u).
def nthroot_scaled(n,k):
    v=n*S**k;lo=0;hi=1<<((v.bit_length()+k-1)//k)
    while hi-lo>1:
        m=(hi+lo)//2
        if m**k<=v:lo=m
        else:hi=m
    return F(lo,S),F(lo+(lo**k!=v),S)
M=10**22;ml,mu=log(M);zl,zu=log(Z)
mellin=[]
# delta=0 exactly integrated; delta=1/4 and 1/2 use roots and directed endpoint intervals.
for k in [0,4,2]:
    if k==0:
        upper=(zu**3/3-F(3,2)*zu**2-(ml**3/3-F(3,2)*ml**2))/(8*pl)
        coarse=zu*(zu-3)*(zu-ml)/(8*pl);sigma='1/2'
    else:
        def poly(u):return k*(u*u-3*u)+k*k*(2*u-3)+2*k**3
        mr,ms=nthroot_scaled(M,k);zr,zs=nthroot_scaled(Z,k)
        upper=(poly(mu)/mr-poly(zl)/zs)/(8*pl)
        coarse=zu*(zu-3)*k*(1/mr-1/zs)/(8*pl);sigma=str(F(1,2)+F(1,k))
    assert 0<upper<coarse
    mellin.append({'sigma':sigma,'finite_integral_upper_rational':str(quant(upper,upper)[1]),'upper_display':float(upper),'coarse_bound_display':float(coarse),'relative_reduction_display':float(1-upper/coarse)})
# Uniform psi bound on requested range.
print(json.dumps({'classification':'FINITE_EXTERNAL_THEOREMS_NO_INDEPENDENT_RH','domain':[M,Z],'sources':{'partial':'https://doi.org/10.1007/s11139-022-00616-x','strong':'https://arxiv.org/abs/1511.02032','published_counts':'https://oeis.org/A080129'},'finite_zero_height':H,'relative_psi_cap':'0.945','relative_psi_upper_display':float(ratio2),'absolute_psi_cap':ce(F(roots(Z)[1])*zu*(zu-3)/(8*pl)),'anchor_calibration':{'old_symmetric_radius_upper':ce(old_anchor),'new_lower_outward':fl(cal_lo),'new_upper_outward':ce(cal_hi),'new_width_upper':ce(cal_hi-cal_lo),'anchor_increment_residual_outward':[fl(D-bu+al),ce(D-bl+au)]},'new_anchor_intervals':{str(x):[fl(l),ce(u)] for x,(l,u) in anchors.items()},'pi_records':records,'finite_mellin_bridge':mellin},indent=2))
