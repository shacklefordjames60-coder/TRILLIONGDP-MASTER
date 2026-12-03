"""Exact rational checks for M0.253–260 analytic sufficient conditions.
Not a proof assistant; assumes the analytic premises documented in ANALYTIC.md.
"""
from fractions import Fraction as Q
import json
S=Q(10400,81); q=Q(4,81); T=18; C=Q(16)
K=26; R=519

def phase_bound(k,r):
    if type(k)!=int or type(r)!=int or min(k,r)<0: raise ValueError('nonnegative integer indices required')
    return max(Q(k+1,T),Q(16*r,T*(T*T-16)))

def real_bounds(a,b):
    a,b=Q(a),Q(b)
    if not 4<a<b<T:raise ValueError('bracket outside scope')
    return C/b**2,C/a**2

def ratio(k,r,a,b):
    phase_bound(k,r)
    lo,hi=real_bounds(a,b)
    return S*q**k/(lo**(k+1)*(1-hi)**r)

def report(parent):
    rows=parent['refined_brackets']; a,b=rows[3]['a'],rows[3]['b'];lo,hi=real_bounds(a,b)
    v=ratio(27,143,a,b)
    if not (phase_bound(K,R)<=Q(3,2) and q<lo and v<1):raise ValueError('analytic constants fail')
    # For k>=27, r<=143 ratio <= v, since q/lo<1 and 1-hi<1.
    # for k<=26 and r<=143 phase bound <3/2<pi/2.
    return {'tail_mass_upper':str(S),'tail_modulus_upper':str(q),'phase_rectangle':{'k_max':K,'r_max':R,'phase_upper':str(phase_bound(K,R))},'all_k_band':{'r_max':143,'fourth_root_bracket':[a,b],'x_lower':str(lo),'x_upper':str(hi),'worst_ratio_at_k27_r143':str(v),'ratio_display':float(v),'ratio_k_multiplier':str(q/lo)},'pick_left_boundary':19,'pick_parabolic_offset':'1/512','universal':'OPEN','certified_artifacts':0}

def pair_imag(A,B,p,y):
    A,B,p,y=map(Q,(A,B,p,y));d=A-p
    if y<=0:raise ValueError('upper half-plane only')
    return (y-B)/(d*d+(y-B)**2)+(y+B)/(d*d+(y+B)**2)

def pair_formula(A,B,p,y):
    A,B,p,y=map(Q,(A,B,p,y));d=A-p
    return 2*y*(d*d+y*y-B*B)/((d*d+(y-B)**2)*(d*d+(y+B)**2))

def pick_sufficient(p,y):
    p,y=map(Q,(p,y));return y>0 and (p<=19 or y*y>=p/16+Q(1,512))

if __name__=='__main__':print(json.dumps(report(json.load(open('parent-reconciliation.json'))),indent=2))
