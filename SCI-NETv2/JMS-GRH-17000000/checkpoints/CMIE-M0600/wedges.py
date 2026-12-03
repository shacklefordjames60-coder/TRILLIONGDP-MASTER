"""Exact rational sufficient wedges from inherited height-32 evidence."""
from fractions import Fraction as Q
from band import inputs,S,c,q
import json,math

def wedge(d,K,L,U):
    if type(d)!=int or type(K)!=int or min(d,K)<1:raise ValueError('scope')
    v=min(q,1/(c*(1+d)))
    j=min(range(len(L)),key=lambda j:math.log(float(v/L[j]))+d*math.log(float((1-c*v)/(1-U[j]))))
    base=(v/L[j])*((1-c*v)/(1-U[j]))**d
    # Round base upwards before exponentiation; exact comparison with the actual base.
    up=Q((base*10**10).__ceil__(),10**10)
    if up>=1 or S/L[j]*up**K>=1:raise ValueError('insufficient wedge')
    val=S/L[j]*up**K
    return {'slope':d,'k_min':K,'known_node':j+1,'base_upper':str(up),'boundary_ratio_upper_1e12':str(Q((val*10**12).__ceil__(),10**12))}
def run():
    L,U,_=inputs();return {'wedges':[wedge(d,k,L,U) for d,k in [(20,10),(30,20),(40,50),(50,200),(55,500),(60,7000)]],'conditional':True,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
