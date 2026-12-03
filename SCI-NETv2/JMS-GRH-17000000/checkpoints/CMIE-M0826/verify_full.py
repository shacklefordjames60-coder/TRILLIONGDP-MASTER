"""Exact full moment model congruence certificate; producer side."""
import improved_operator as o,json,sys
h=o.enclosures(json.load(open(sys.argv[1])));m=int(sys.argv[2]);rows=[]
for kind in ['H0','H1','611383H0/1000000-H1']:
 try:r=o.verify(h,kind,o.propose(h,m,kind))
 except (ValueError,ZeroDivisionError) as e:r={'rank':m,'kind':kind,'conditional_pass':False,'reason':str(e)}
 rows.append(r);print(kind,r['conditional_pass'],r.get('minimum_margin'),file=sys.stderr,flush=True)
print(json.dumps({'results':rows}))
