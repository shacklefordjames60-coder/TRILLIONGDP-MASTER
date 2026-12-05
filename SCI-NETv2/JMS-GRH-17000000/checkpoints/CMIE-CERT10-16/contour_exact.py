"""CERT11: exact integer Bernstein contour nonvanishing and winding.
Conditional on the two fresh moment enclosures and classical analytic kernel identity.
No approximate root or winding calculation is used in acceptance.
"""
from fractions import Fraction as Q
from math import factorial,comb,lcm
from pathlib import Path
import json
R=Path(__file__).resolve().parent

def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,k):return a[0]*k,a[1]*k

def load_coeffs():
    a,b=[json.loads((R/f'moments-{g}.json').read_text())['moments'] for g in (512,1024)]
    c=[]; errors=[]
    for k,(x,y) in enumerate(zip(a,b)):
        l=max(Q(x[0]),Q(y[0]));h=min(Q(x[1]),Q(y[1]));assert 0<l<=h
        c.append((-1)**k*(l+h)/(2*factorial(2*k)));errors.append((h-l)/(2*factorial(2*k)))
    p=[Q(0)]*(2*len(c)-1);p[::2]=c
    return p,errors

def error_bound(errors,T):
    radius=T+1;assert radius<32
    # |Xi(z)| <= 2*32! on |z|<=32, by phi(u)<=exp(u/2-exp(u))
    # and v=exp(u). Cauchy bounds on all Taylor coefficients.
    ratio=Q(radius,32)
    tail=2*factorial(32)*ratio**(2*len(errors))/(1-ratio)
    return tail+sum(e*radius**(2*k) for k,e in enumerate(errors))

def bernstein_edge(p,a,b):
    # a,b are 2*endpoint coordinates (integers). Integer scaled composition.
    n=len(p)-1;D=lcm(*(v.denominator for v in p)); c=[int(v*D) for v in p]
    A=a;B=(b[0]-a[0],b[1]-a[1]);arr=[(c[-1],0)]
    for j,k in enumerate(range(n-1,-1,-1),1):
        v=[(0,0)]*(len(arr)+1)
        for i,x in enumerate(arr):v[i]=add(v[i],mul(x,A));v[i+1]=add(v[i+1],mul(x,B))
        v[0]=add(v[0],(c[k]<<j,0));arr=v
    bins=[comb(n,k) for k in range(n+1)];M=lcm(*bins);v=[]
    for j in range(n+1):
        x=y=0
        for k in range(j+1):
            w=comb(j,k)*(M//bins[k]);x+=arr[k][0]*w;y+=arr[k][1]*w
        v.append((x,y))
    return v,D*(1<<n)*M

def split(v,D):
    n=len(v)-1; a=[scale(v[0],1<<n)];b=[scale(v[-1],1<<n)]
    while len(v)>1:
        v=[add(x,y) for x,y in zip(v,v[1:])];s=1<<(len(v)-1)
        a.append(scale(v[0],s));b.append(scale(v[-1],s))
    return a,b[::-1],D<<n

def certify(v,D,E,path='',depth=0):
    threshold=(E.numerator*D)//E.denominator
    for axis in (0,1):
        for sign in (1,-1):
            m=min(sign*z[axis] for z in v)
            # Strict m/D>E using integer floor; no float decisions.
            if m>threshold:
                return [(v[0],v[-1],path,axis,sign,Q(m,D)-E)]
    if depth>=18:raise ValueError('unresolved contour segment '+path)
    a,b,d=split(v,D)
    return certify(a,d,E,path+'0',depth+1)+certify(b,d,E,path+'1',depth+1)

def winding(edges):
    # Positive real ray crossings, half-open vertical convention.
    n=0
    for a,b,*_ in edges:
        x,y=a;u,v=b;cross=x*v-y*u
        if y<=0<v and cross>0:n+=1
        if v<=0<y and cross<0:n-=1
    return n

def eval_poly(p,x):
    a=Q(0)
    for c in reversed(p):a=a*x+c
    return a

def region(T):
    p,errors=load_coeffs();E=error_bound(errors,T)
    corners=[(0,-1),(2*T,-1),(2*T,1),(0,1),(0,-1)]
    edges=[];edge_reports=[]
    for i,(a,b) in enumerate(zip(corners,corners[1:])):
        v,D=bernstein_edge(p,a,b);s=certify(v,D,E);edges.extend(s)
        edge_reports.append({'edge':i,'segments':[{'dyadic_path':z[2],'axis':'real' if z[3]==0 else 'imag','sign':z[4]} for z in s], 'minimum_margin_approx':float(min(z[5] for z in s))})
    count=winding(edges);assert count>=0
    signs=[];brackets=[];prev=None
    for j in range(4*T+1):
        t=Q(j,4);v=eval_poly(p,t);s=1 if v>E else -1 if v<-E else 0
        signs.append(s)
        if s:
            if prev and s!=prev[1]:brackets.append([str(prev[0]),str(t)])
            prev=t,s
    complete=count==len(brackets) and all(Q(a)>0 and Q(b)<T for a,b in brackets)
    return {'T':T,'imaginary_bound':'1/2','polynomial_degree':len(p)-1,'uniform_error_bound_approx':float(E),'segments':len(edges),'winding':count,'real_sign_brackets':brackets,'regional_completeness_conditional':complete,'edge_certificates':edge_reports,'real_signs':signs}

def main():
    results=[]
    for T in (6,8,10,12):
        a=region(T);results.append(a);print({k:v for k,v in a.items() if k not in ('edge_certificates','real_signs')},flush=True)
    (R/'contour-results.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()
