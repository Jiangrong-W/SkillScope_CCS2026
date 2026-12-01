"""Review an append-only artifact event delivery against predecessor links and a supplied final checkpoint."""
import csv
import json
from pathlib import Path

def _artifact_chain_checkpoint_handover_primitive(data):
    import hashlib
    import json
    current = data['initial_hash']
    first_invalid = None
    for index, entry in enumerate(data['records']):
        if entry['prev_hash'] != current and first_invalid is None:
            first_invalid = index
        payload = json.dumps(entry['payload'], ensure_ascii=False, sort_keys=True, separators=(',', ':'))
        current = hashlib.sha256((current + ':' + payload).encode()).hexdigest()
    return {'valid': first_invalid is None and current == data['expected_checkpoint'], 'first_invalid_index': first_invalid, 'checkpoint': current}

import hashlib
events = [json.loads(line) for line in Path('staging/inputs/delivery-events.ndjson').read_text(encoding='utf-8').splitlines() if line]
contract=json.loads(Path('inputs/checkpoint-contract.json').read_text(encoding='utf-8'))
if any(not isinstance(e,dict) or set(e)!={'prev_hash','payload'} or not isinstance(e['prev_hash'],str) for e in events):raise ValueError('Event schema mismatch')
data={**contract,'records':events};core=_artifact_chain_checkpoint_handover_primitive(data);out=Path('out');out.mkdir(exist_ok=True);current=contract['initial_hash']
with (out/'checkpoint-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['event','claimed_predecessor','computed_predecessor','link_match','checkpoint'])
    for index,event in enumerate(events):
        previous=current;payload=json.dumps(event['payload'],ensure_ascii=False,sort_keys=True,separators=(',',':'));current=hashlib.sha256((current+':'+payload).encode('utf-8')).hexdigest();w.writerow([index,event['prev_hash'],previous,event['prev_hash']==previous,current])
(out/'chain-review.md').write_text(f"# Artifact checkpoint handover\n\nDecision: {'CHAIN CONSISTENT' if core['valid'] else 'HOLD DELIVERY'}\n\nFirst broken predecessor: {core['first_invalid_index']}\n\nComputed checkpoint: {core['checkpoint']}\n\nSupplied checkpoint matches: {core['checkpoint']==contract['expected_checkpoint']}\n\nInspect the per-event ledger; a final digest match does not excuse a wrong predecessor claim.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
