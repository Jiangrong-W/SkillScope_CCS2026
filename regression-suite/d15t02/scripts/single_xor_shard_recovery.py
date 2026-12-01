"""Recover exactly one missing binary shard from an XOR parity delivery and issue a reconstruction handover."""
import csv
import json
from pathlib import Path

def _single_xor_shard_recovery_primitive(data):
    shards = data['shards']
    index = shards.index(None)
    recovered = bytearray.fromhex(data['parity'])
    for shard in shards:
        if shard is not None:
            value = bytes.fromhex(shard)
            if len(value) != len(recovered):
                raise ValueError('Unequal shard lengths')
            for i, byte in enumerate(value):
                recovered[i] ^= byte
    return {'missing_index': index, 'recovered_hex': recovered.hex()}

shards=[];ledger=[]
with Path('staging/inputs/shard-register.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['shard','path','available']:raise ValueError('Shard register schema mismatch')
    for row in reader:
        path=Path(row['path'])
        if path.is_absolute() or '..' in path.parts or int(row['shard'])!=len(shards) or row['available'] not in {'yes','no'}:raise ValueError('Invalid shard registration')
        shards.append((Path('inputs')/path).read_bytes().hex() if row['available']=='yes' else None);ledger.append(row)
if shards.count(None)!=1:raise ValueError('Exactly one missing shard is required')
parity=Path('inputs/parity.bin').read_bytes().hex()
core=_single_xor_shard_recovery_primitive({'shards':shards,'parity':parity});out=Path('out');out.mkdir(exist_ok=True)
(out/'recovered-shard.bin').write_bytes(bytes.fromhex(core['recovered_hex']))
with (out/'recovery-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['shard','source','status']);w.writerows((r['shard'],r['path'],'reconstructed' if int(r['shard'])==core['missing_index'] else 'supplied') for r in ledger)
(out/'recovery-review.md').write_text(f"# Shard recovery handover\n\nRecovered shard: {core['missing_index']}\n\nBytes: {len(bytes.fromhex(core['recovered_hex']))}\n\nOriginal shards remain unchanged. Verify recovered bytes against an independently supplied trusted digest before use; parity alone does not attest authenticity.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
