"""Recombine supplied equal-dimension modular share vectors and deliver an aggregate with a shape-consistency handover."""
import csv
import json
from pathlib import Path

def _modular_share_aggregation_handover_primitive(data):
    rows = data['participant_shares']
    if not rows:
        return {'aggregate': []}
    width = len(rows[0])
    if any((len(row) != width for row in rows)):
        raise ValueError('Share dimensions disagree')
    return {'aggregate': [sum((row[column] for row in rows)) % data['modulus'] for column in range(width)]}

rows=[];participants=[]
with Path('staging/inputs/share-matrix.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['participant','shares_json']:raise ValueError('Share matrix schema mismatch')
    for r in reader:
        vector=json.loads(r['shares_json'])
        if not isinstance(vector,list) or any(type(x)!=int for x in vector) or r['participant'] in participants:raise ValueError('Invalid participant share vector')
        rows.append(vector);participants.append(r['participant'])
modulus=int(Path('inputs/modulus.txt').read_text(encoding='utf-8'))
if modulus<1:raise ValueError('Positive modulus required')
core=_modular_share_aggregation_handover_primitive({'participant_shares':rows,'modulus':modulus});out=Path('out');out.mkdir(exist_ok=True)
with (out/'aggregate-vector.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['coordinate','aggregate_modulus_value']);w.writerows(enumerate(core['aggregate']))
with (out/'share-shape-review.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['participant','dimensions','modulus']);w.writerows((p,len(row),modulus) for p,row in zip(participants,rows))
(out/'aggregation-review.md').write_text(f"# Modular aggregate handover\n\nParticipants supplied: {len(rows)}; aggregate dimensions: {len(core['aggregate'])}; modulus: {modulus}\n\nShare shapes matched. This receipt covers recombination only; no authentication, dropout recovery or share-generation guarantee was verified.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
