"""Conditional regional extension using CERT17 moments; exact arithmetic."""
import json, os, sys
from pathlib import Path
R=Path(__file__).resolve().parent
P=Path(os.environ.get('CMIE_CERT17',str(R.parent/'CMIE-CERT17')))
sys.path.insert(0,str(P))
import replay as r

def main():
    p,e=r.load_pair([P/'moments-512-256.json',P/'moments-1024-256.json'],256)
    results=[]
    for T,k in [(36,224),(40,256),(42,256)]:
        try:
            out=r.region(p[:2*k+1],e[:k+1],T)
            print(T,out['winding'],out['segments'],out['regional_completeness_conditional'],flush=True)
        except (ValueError,AssertionError) as ex:
            out={'T':T,'status':'INCONCLUSIVE','reason':str(ex)}
            print(T,out,flush=True)
        results.append(out)
        (R/'contours.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__': main()
