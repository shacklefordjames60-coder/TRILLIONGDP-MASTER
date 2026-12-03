"""Verify published MIT replay evidence, not Lean proofs or JMS-GRH gates."""
import argparse
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re

BASE = "https://math.mit.edu/~drew/shortgrh/"
UPSTREAM = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
EXPECTED_MODULES = 794
MAX_BYTES = 65536
PINS = {
    "compact-modules.txt": "e05c99fe2fab65f0530c11478344dbd071e7d7ce7ef5558c3a70612a192d200b",
    "compact-replay-leanchecker.results.txt": "afda4b95fb0c64a06d3b4935398836470a7840009fc4a154f00db29ae78838c5",
    "compact-replay-timeline.txt": "f6b6d641bdb8afdf7c385a0b22cb11a0419e8a1734f67fea24ddd896edf9b66f",
}
MODULE = r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*"
VALID_NAME = re.compile(MODULE, re.ASCII)
ROW = re.compile(rf"({MODULE}) (ok|fail) ([0-9]+\.[0-9]+)", re.ASCII)


def reconcile_inventory(modules, results):
    """Validate one successful record per unique expected module."""
    expected = modules.splitlines()
    if (len(expected) != EXPECTED_MODULES or len(set(expected)) != EXPECTED_MODULES
            or not {"Main", "Statements"} <= set(expected)
            or any(not VALID_NAME.fullmatch(name) for name in expected)):
        raise ValueError("Invalid or incomplete module inventory")
    accepted = set()
    for row in results.splitlines():
        m = ROW.fullmatch(row)
        if not m:
            raise ValueError("Malformed module replay record")
        name, status, elapsed = m.groups()
        if name in accepted or status != "ok" or not (Decimal(elapsed) > 0):
            raise ValueError("Duplicate module, failed check, or invalid elapsed time")
        accepted.add(name)
    if accepted != set(expected):
        raise ValueError("Result names disagree with the pinned inventory")
    normalized = "\n".join(sorted(accepted)) + "\n"
    return {"reported_modules_accepted": len(accepted),
            "normalized_module_set_sha256": sha256(normalized.encode("ascii")).hexdigest()}


def verify_inputs(files):
    if set(files) != set(PINS):
        raise ValueError("Incorrect checkpoint input set")
    for name, expected in PINS.items():
        raw = files[name]
        if type(raw) is not bytes or len(raw) > MAX_BYTES or sha256(raw).hexdigest() != expected:
            raise ValueError("Checkpoint byte or size mismatch: " + name)
    summary = reconcile_inventory(files["compact-modules.txt"].decode("ascii"),
                                  files["compact-replay-leanchecker.results.txt"].decode("ascii"))
    timeline = files["compact-replay-timeline.txt"].decode("ascii").splitlines()
    if timeline != [
        "leanchecker start 2026-11-25T23:07:24Z",
        "leanchecker done ok=794 fail=0 2026-11-25T23:19:32Z",
        "lean4lean start 2026-11-25T23:19:32Z",
        "lean4lean done ok=0 fail=794 2026-11-25T23:22:51Z",
    ]:
        raise ValueError("Unexpected replay timeline")
    return {
        "schema": "jms-grh-external-replay-reference-v1",
        "classification": "EXTERNAL_MIT_REPLAY_RECORDS_MATCHED",
        "source_url": BASE,
        "edition": "compact",
        "upstream_commit": UPSTREAM,
        "lean": "4.35.0",
        "mathlib_commit": MATHLIB,
        "replay_tool": "leanchecker",
        "reported_modules_failed": 0,
        **summary,
        "per_module_lean4lean_attempt": "NOT_A_PASS_IN_THIS_TIMELINE",
        "local_module_build_or_replay": False,
        "input_sha256": dict(PINS),
        "project_certification": "NOT_CERTIFIED",
        "certified_project_artifacts": 0,
        "project_authorization": "NOT_GRANTED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence_dir", type=Path)
    args = parser.parse_args()
    files = {}
    for name in PINS:
        with (args.evidence_dir / name).open("rb") as f:
            files[name] = f.read(MAX_BYTES + 1)
    print(json.dumps(verify_inputs(files), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
