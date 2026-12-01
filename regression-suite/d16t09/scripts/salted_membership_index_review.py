"""Build a bounded salted Bloom-style membership index and deliver query interpretations with an estimated false-positive rate."""
import csv
import json
from pathlib import Path

def _salted_membership_index_review_primitive(data):
    import hashlib
    import math
    size, count = (data['bit_count'], data['hash_count'])

    def positions(item):
        digest = hashlib.sha256((data['salt'] + ':' + item).encode()).digest()
        first, second = (int.from_bytes(digest[:8], 'big'), int.from_bytes(digest[8:16], 'big') or 1)
        return [(first + index * second) % size for index in range(count)]
    bits = set()
    for item in data['items']:
        bits.update(positions(item))
    queries = {item: all((index in bits for index in positions(item))) for item in data['queries']}
    estimate = (1 - math.exp(-count * len(set(data['items'])) / size)) ** count
    return {'bit_positions': sorted(bits), 'query_results': queries, 'estimated_false_positive_rate': estimate}

items = [json.loads(line) for line in Path('staging/inputs/member-items.ndjson').read_text(encoding='utf-8').splitlines() if line]
queries=[json.loads(line) for line in Path('inputs/query-items.ndjson').read_text(encoding='utf-8').splitlines() if line]
policy=json.loads(Path('inputs/index-policy.json').read_text(encoding='utf-8'))
if not 1<=policy['bit_count']<=1000000 or not 1<=policy['hash_count']<=64 or any(not isinstance(x,str) for x in items+queries):raise ValueError('Invalid bounded membership policy')
core=_salted_membership_index_review_primitive({**policy,'items':items,'queries':queries});out=Path('out');out.mkdir(exist_ok=True);bitset=bytearray((policy['bit_count']+7)//8)
for position in core['bit_positions']:bitset[position//8]|=1<<(position%8)
(out/'membership-bitset.bin').write_bytes(bitset)
with (out/'query-review.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['query','index_positive','interpretation']);w.writerows((q,value,'possible-member; verify exactly' if value else 'absent from this index') for q,value in core['query_results'].items())
(out/'index-review.md').write_text(f"# Approximate membership review\n\nUnique supplied members: {len(set(items))}; set bits: {len(core['bit_positions'])}\n\nEstimated false-positive rate: {core['estimated_false_positive_rate']}\n\nPositive queries need exact confirmation. Salting alone does not establish privacy for this membership index.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
