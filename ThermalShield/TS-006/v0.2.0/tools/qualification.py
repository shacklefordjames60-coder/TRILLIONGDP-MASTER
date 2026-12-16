"""Conservative documentation screen. Cannot grant physical deployment authorization."""
import json
from pathlib import Path
GATES = tuple(f'G{i}' for i in range(8))

def assess(records):
    if not isinstance(records, dict) or set(records) != set(GATES):
        raise ValueError('Exactly G0 through G7 required')
    missing = []
    for gate in GATES:
        item = records[gate]
        if not isinstance(item, dict) or item.get('status') != 'REVIEWED_PASS' or not all(isinstance(item.get(k), str) and item[k].strip() for k in ('evidence_id','reviewer','approval_reference')):
            missing.append(gate)
    return {'status':'BLOCKED' if missing else 'DOCUMENTATION_READY_FOR_INDEPENDENT_REVIEW', 'open_gates':missing, 'deployment_authorized':False, 'certified':False}

if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1] / 'records' / 'gate_status.json'
    print(json.dumps(assess(json.loads(path.read_text())), indent=2))
