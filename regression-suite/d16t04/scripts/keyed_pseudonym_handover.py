"""Create stable keyed pseudonyms for an explicitly supplied record set and issue a collision-aware linkage handover."""
import csv
import json
from pathlib import Path

def _keyed_pseudonym_handover_primitive(data):
    import hashlib
    import hmac
    records, identities = ([], set())
    for record in data['records']:
        identity = str(record['id'])
        identities.add(identity)
        token = hmac.new(data['key'].encode(), identity.encode(), hashlib.sha256).hexdigest()[:data['token_length']]
        records.append({**{key: value for key, value in record.items() if key != 'id'}, 'pseudonym': token})
    return {'records': records, 'unique_identity_count': len(identities)}

records = [json.loads(line) for line in Path('staging/inputs/identity-records.ndjson').read_text(encoding='utf-8').splitlines() if line]
key=Path('inputs/linkage-key.txt').read_text(encoding='utf-8');length=int(Path('inputs/token-length.txt').read_text(encoding='utf-8'))
if not key or not 1<=length<=64 or any(not isinstance(r,dict) or 'id' not in r for r in records):raise ValueError('Invalid keyed linkage contract')
core=_keyed_pseudonym_handover_primitive({'records':records,'key':key,'token_length':length});out=Path('out');out.mkdir(exist_ok=True)
token_ids={}
for original,staged in zip(records,core['records']):token_ids.setdefault(staged['pseudonym'],set()).add(str(original['id']))
collisions=[token for token,ids in token_ids.items() if len(ids)>1]
(out/'pseudonymized-records.ndjson').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in core['records']) or '\n',encoding='utf-8')
with (out/'linkage-quality.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['pseudonym','observations','distinct_source_identities','status']);w.writerows((token,sum(r['pseudonym']==token for r in core['records']),len(ids),'collision-hold' if len(ids)>1 else 'link-consistent') for token,ids in sorted(token_ids.items()))
(out/'linkage-review.md').write_text(f"# Keyed linkage handover\n\nUnique source identities: {core['unique_identity_count']}\n\nDecision: {'HOLD TOKEN COLLISIONS' if collisions else 'STAGED LINKAGE CONSISTENT'}\n\nNo key or original identifiers are included in the report. Pseudonyms remain linkable and are not anonymous identities.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
