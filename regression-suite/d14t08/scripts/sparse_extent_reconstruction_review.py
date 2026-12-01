"""Validate a sparse extent delivery and reconstruct its byte image only when all ranges are nonoverlapping and in bounds."""
import csv
import json
from pathlib import Path

def _sparse_extent_reconstruction_review_primitive(data):
    size = data['size']
    content, occupied = (bytearray(size), set())
    for extent in data['extents']:
        raw = extent['text'].encode('utf-8')
        start = extent['offset']
        positions = set(range(start, start + len(raw)))
        if start < 0 or start + len(raw) > size or occupied.intersection(positions):
            return {'valid': False, 'hex': None, 'allocated_bytes': 0}
        content[start:start + len(raw)] = raw
        occupied.update(positions)
    return {'valid': True, 'hex': content.hex(), 'allocated_bytes': len(occupied)}

size=int(Path('inputs/logical-size.txt').read_text(encoding='utf-8'))
if not 0<=size<=10000000:raise ValueError('Logical size outside bounded image contract')
with Path('staging/inputs/extent-manifest.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['offset','text']:raise ValueError('Extent schema mismatch')
    extents=[{'offset':int(r['offset']),'text':r['text']} for r in reader]
core=_sparse_extent_reconstruction_review_primitive({'size':size,'extents':extents});out=Path('out');out.mkdir(exist_ok=True)
occupied=set()
with (out/'extent-review.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['extent','offset','utf8_bytes','end','review'])
    for i,r in enumerate(extents):
        end=r['offset']+len(r['text'].encode('utf-8'));positions=set(range(r['offset'],end))
        reason='out-of-bounds' if r['offset']<0 or end>size else 'overlap' if occupied&positions else 'range-clear';w.writerow([i,r['offset'],len(r['text'].encode('utf-8')),end,reason]);occupied|=positions
if core['valid']:(out/'reconstructed.bin').write_bytes(bytes.fromhex(core['hex']))
(out/'reconstruction-status.txt').write_text(('RECONSTRUCTED' if core['valid'] else 'WITHHELD')+'\n',encoding='utf-8')
(out/'reconstruction-review.md').write_text(f"# Extent reconstruction review\n\nDecision: {'RECONSTRUCTED' if core['valid'] else 'WITHHELD INVALID EXTENTS'}\n\nLogical bytes: {size}; payload bytes accepted: {core['allocated_bytes']}\n\nReview extent-review.csv. Zero-filled logical gaps do not imply physical disk allocation.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
