"""Synthetic perturbation demonstration, not a Hecke zero claim."""
from fractions import Fraction as Q
from finite_operator import enclosures,verify
import json

def run(s,certs):
 h=enclosures(s);A=2**704;v=Q(16,A*A);e=2*v
 # conjugate nodes 16/(A±i/2)^2 have real combined moments of abs <=2v^(k+1)<=2v
 expanded=[(l-e,u+e) for l,u in h];rows=[]
 for r in certs['results']:
  if r['rank']==40:
   a=verify(expanded,r['kind'],r['proposal']);rows.append({'kind':r['kind'],'conditional_pass':a['conditional_pass'],'minimum_margin':a['minimum_margin']})
 return {'synthetic_only':True,'ordinate_real':'2^704','ordinate_imag':'±1/2','node_abs_upper':str(v),'uniform_moment_perturbation_upper':str(e),'checks':rows,'universal':'OPEN'}
if __name__=='__main__':print(json.dumps(run(json.load(open('spectral-input.json')),json.load(open('support-results.json'))),indent=2))
