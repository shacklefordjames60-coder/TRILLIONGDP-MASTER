"""Rational bounds for the residual resolvent, conditional on finite model and inherited strip geometry."""
from fractions import Fraction as Q
import json
B=Q(64,4095); c=B/2; n=40; S=Q(7,5)
def disk_bound(R):
 R=Q(R);d=1-c*R
 if R<0 or d<=0:raise ValueError('radius')
 q=c*R/d
 if q>=1:raise ValueError('outside disk guarantee')
 return S*q**n/(d*(1-q))
def run():
 return {'support_disk_diameter':str(B),'moment_matches':n,'total_absolute_mass_upper':str(S),'rows':[{'radius':r,'error_upper':str(disk_bound(r)),'display':float(disk_bound(r))} for r in (8,16,32,48)],'universal':'OPEN'}
if __name__=='__main__':print(json.dumps(run(),indent=2))
