#!/usr/bin/env bash
# Run ONLY in a reviewer-controlled isolated checkout with a pinned toolchain.
set -euo pipefail
cd "$(dirname "$0")"
command -v lean >/dev/null; command -v lake >/dev/null
lean --version
lake update
python - <<'PY'
import json
from pathlib import Path
expected=json.loads(Path('expected-lean-dependencies.json').read_text())['packages']
actual={x['name']:x['rev'] for x in json.loads(Path('lake-manifest.json').read_text())['packages']}
if actual!=expected:raise SystemExit('Dependency closure mismatch: '+str(actual))
PY
lake env lean -o FiniteCertificate.olean FiniteCertificate.lean
lake env lean -o FiniteRootTheorem.olean FiniteRootTheorem.lean
LEAN_PATH=".:${LEAN_PATH:-}" lake env lean AxiomAudit.lean | tee axiom-audit.log
# Screening only; reviewer must inspect every axiom declaration against policy.
if grep -E 'sorryAx|warning: declaration uses .sorry.' axiom-audit.log; then exit 1; fi
