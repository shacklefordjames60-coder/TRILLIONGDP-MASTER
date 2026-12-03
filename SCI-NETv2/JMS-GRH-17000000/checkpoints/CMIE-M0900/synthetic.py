"""Exact conjugate-pair negative control, not actual Hecke data."""
from cosine import *
from cheb_growth import cm

def synthetic():
    t=(Q(33),Q(1,2));z=cm(t,t);den=z[0]**2+z[1]**2;x=(16*z[0]/den,-16*z[1]/den)
    y=(64*x[0],64*x[1]);p=x;h=[]
    for _ in range(160):
        h.append(rnd(2*p[0]));p=cm(p,y)
    for s in range(2,513,2):
        row=eval_at(s,h)
        if row['status']=='VIOLATION':return {'synthetic_only':True,'first_grid_violation':s,'value':row['display'],'mass':float(2*x[0]),'exact_type':str(Q(2,1)/(33**2+Q(1,4))), 'enclosure':row['interval']}
    raise AssertionError('negative control not detected')
if __name__=='__main__':print(json.dumps(synthetic(),indent=2))
