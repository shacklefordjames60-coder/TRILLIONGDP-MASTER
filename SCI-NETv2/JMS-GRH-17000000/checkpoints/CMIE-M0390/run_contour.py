from contour import Engine
from recordcheck import check
import json
from pathlib import Path
p=json.load(open('parent-zero-brackets.json'))['rows']; q=json.load(open('sign-extension-results.json'))['rows']
bs=[(r['lower'],r['upper']) for r in p]+[(r['a'],r['b']) for r in q]
r=Engine(32).run(bs,maxdepth=14)
Path('contour-T32.json').write_text(json.dumps(r)); Path('contour-replay.json').write_text(json.dumps(check(r),indent=2));print({k:v for k,v in r.items() if k not in ('records','brackets')})
