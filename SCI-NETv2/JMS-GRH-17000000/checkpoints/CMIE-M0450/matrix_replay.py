"""Reproduce the executed rank sweeps; approximate proposal, exact acceptance."""
import json,sys
import finite_operator as old
import improved_operator as new

def run(mode):
 if mode=='legacy':mod=old;source='spectral-input.json';ranks=(44,48,52);kinds=('H0','H1','5H0/8-H1')
 elif mode=='fresh':mod=new;source='fresh-spectral.json';ranks=(44,48,52,56,60);kinds=('H0','H1','5H0/8-H1')
 elif mode=='tight':mod=new;source='fresh-spectral.json';ranks=(56,60);kinds=('611383H0/1000000-H1',)
 else:raise ValueError('mode')
 h=mod.enclosures(json.load(open(source)));out=[]
 for m in ranks:
  for k in kinds:
   try:r=mod.verify(h,k,mod.propose(h,m,k))
   except Exception as e:r={'rank':m,'kind':k,'conditional_pass':False,'reason':str(e)}
   out.append(r)
 return out
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
