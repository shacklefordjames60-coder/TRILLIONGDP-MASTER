#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v lean >/dev/null
command -v lake >/dev/null
lean --version | tee lean-version.log
grep -F 'version 4.35.0' lean-version.log >/dev/null
python - <<'PY'
import json, subprocess
from pathlib import Path
expected=json.loads(Path('expected-lean-dependencies.json').read_text())['packages']
actual={x['name']:x['rev'] for x in json.loads(Path('lake-manifest.json').read_text())['packages']}
if expected != actual: raise SystemExit('Dependency manifest mismatch')
for name,rev in expected.items():
    p=Path('.lake/packages')/name
    actual_rev=subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'],text=True).strip()
    if actual_rev != rev: raise SystemExit('Dependency checkout mismatch: '+name)
    if subprocess.check_output(['git','-C',str(p),'status','--porcelain','--untracked-files=no'],text=True).strip():
        raise SystemExit('Tracked dependency files modified: '+name)
PY
lake build FiniteCertificate FiniteRootTheorem
lake env lean -DwarningAsError=true AxiomAudit.lean | tee axiom-audit.log
python - <<'PY'
import re
from pathlib import Path
allowed={'propext','Classical.choice','Quot.sound'}
expected={'CMIE.negative_horner_step','CMIE.exact_horner_scale','CMIE.positive_witness','CMIE.negative_witness','CMIE.separated_intervals','CMIE.sign_change_open','CMIE.finite_negative_roots'}
seen=set()
for line in Path('axiom-audit.log').read_text().splitlines():
    m=re.fullmatch(r"'([^']+)' depends on axioms: \[(.*)\]",line.strip())
    z=re.fullmatch(r"'([^']+)' does not depend on any axioms",line.strip())
    if m:
        name=m[1]; axioms={a.strip() for a in m[2].split(',') if a.strip()}
        if name not in expected or name in seen or not axioms<=allowed: raise SystemExit('Unexpected declaration or axiom: '+line)
        seen.add(name)
    elif z:
        if z[1] not in expected or z[1] in seen: raise SystemExit('Unexpected declaration: '+line)
        seen.add(z[1])
    elif line.strip(): raise SystemExit('Unrecognized audit output: '+line)
if seen!=expected: raise SystemExit('Missing declaration audits: '+str(expected-seen))
print('Seven declaration axiom allowlist checks passed; producer CI only.')
PY
