"""Exact synthetic infinite-node countermodel; not actual Hecke evidence."""
from fractions import Fraction as Q
import json

def cmul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def node(a,b=Q(1,2)):
    a,b=Q(a),Q(b); den=(a*a+b*b)**2
    return (16*(a*a-b*b)/den,-32*a*b/den)
def moments(count,pairs=(33,35)):
    # Positive nodes (3/5) 2^(-j), j>=0, and two nonreal pairs.
    # Infinite real-node contribution is summed exactly as a geometric series.
    if type(count)!=int or count<1:raise ValueError('scope')
    zs=[node(a) for a in pairs]; ps=zs[:]; out=[]
    for k in range(1,count+1):
        out.append(Q(3,5)**k/(1-Q(1,2)**k)+2*sum(z[0] for z in ps))
        ps=[cmul(z,w) for z,w in zip(zs,ps)]
    return out

def pivots(h,n):
    if type(n)!=int or n<1 or len(h)<2*n-1:raise ValueError('scope')
    A=[[Q(h[i+j]) for j in range(n)] for i in range(n)];d=[]
    for i in range(n):
        p=A[i][i]
        if not p:raise ValueError('zero pivot: no verdict for this algorithm')
        d.append(p)
        for j in range(i+1,n):
            for k in range(j,n):
                A[j][k]-=A[i][j]*A[i][k]/p
                A[k][j]=A[j][k]
    return d

def run(n=18):
    h=moments(2*n-1);d=pivots(h,n);rows=[];neg=0
    for i,p in enumerate(d,1):
        neg+=int(p<0)
        rows.append({'rank':i,'pivot_sign':1 if p>0 else -1,'negative_inertia':neg,'positive_inertia':i-neg,'determinant_sign':(-1)**neg,'positive_definite':neg==0})
    if neg!=2:raise ValueError('two negative directions not established')
    first=next(row['rank'] for row in rows if row['negative_inertia']==2)
    return {'model':'synthetic infinite geometric real nodes plus two distinct nonreal conjugate pairs','nonreal_pair_heights':[33,35],'rows':rows,'first_rank_two_negative':first,'eventual_positive_determinants_from_rank':first,'universal_hecke':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
