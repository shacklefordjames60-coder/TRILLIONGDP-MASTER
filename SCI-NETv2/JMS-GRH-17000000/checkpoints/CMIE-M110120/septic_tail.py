"""Exact grouped Bernstein enclosure of septic tail from N=65536."""
from fractions import Fraction as Q
from tail import caps
from grouped import box
from sharpen import run as parent
from math import factorial
import json
N=65536

def run():
    a=Q(9);c=Q(73,100);eta=Q(733,1000);s=Q(1,255)
    B=caps(7,N,a,c)
    ch={'parent_sextic':parent()['pass'], 'exp_bound':sum(Q(1,factorial(k)) for k in range(9))+Q(1,factorial(9))/(1-Q(1,10))<Q(2719,1000), 'saddle':a*Q(4,3)*Q(2719,1000)**9<2*N+1,'fsecond':2*Q(1201,1000)/a-Q(2*N,2*N+1)<-eta,'gap_lower':eta*(1-eta/(2*(N+2)))>=c,'gap_upper':Q(1,N)+Q(1,N*N)<=s*s, 'sqrt_c':Q(85,100)**2<c,'negative_points':5*s<1}
    pts=[-5,Q(-25,8),Q(-15,8),Q(-1,2),Q(1,2),Q(15,8),Q(25,8),5]
    rows=[]
    for i,x in enumerate(pts):
        lo,hi=box(7,x,s,B); rows.append({'x':str(x),'lower':str(lo),'upper':str(hi),'lower_approx':float(lo),'upper_approx':float(hi),'pass':lo>0 if (-1)**(7-i)>0 else hi<0})
    return {'threshold':N,'checks':ch,'caps':[str(x) for x in B],'signs':rows,'pass':all(ch.values()) and all(x['pass'] for x in rows)}
if __name__=='__main__':
    r=run();print(json.dumps(r,indent=2));assert r['pass']
