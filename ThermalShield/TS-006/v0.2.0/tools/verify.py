"""Verify archive payload against SHA-256 manifest; Python 3 standard library."""
from pathlib import Path
import hashlib
import sys
root = Path(__file__).resolve().parents[1]
expected = {}
for line in (root / "MANIFEST.sha256").read_text().splitlines():
    digest, name = line.split("  ", 1)
    expected[name] = digest
actual = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
          if p.is_file() and p.name != "MANIFEST.sha256" and ".git" not in p.relative_to(root).parts
          and "__pycache__" not in p.relative_to(root).parts}
errors = []
for name in sorted(set(expected) | set(actual)):
    if name not in expected or name not in actual:
        errors.append(f"Missing or unexpected: {name}")
    elif hashlib.sha256(actual[name].read_bytes()).hexdigest() != expected[name]:
        errors.append(f"Hash mismatch: {name}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"Verified {len(expected)} files (SHA-256). No engineering tests implied.")
