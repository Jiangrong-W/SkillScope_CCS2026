"""Check a zlib artifact against a size and digest contract, withholding decompressed delivery on corruption, limits or mismatch."""
import csv
import json
from pathlib import Path

def _bounded_compressed_artifact_acceptance_primitive(data):
    import base64
    import hashlib
    import zlib
    try:
        decoder = zlib.decompressobj()
        content = decoder.decompress(base64.b64decode(data['compressed_base64']), data['max_bytes'] + 1)
        exceeded = len(content) > data['max_bytes'] or bool(decoder.unconsumed_tail)
        if exceeded:
            return {'valid': False, 'length': len(content), 'sha256': None, 'limit_exceeded': True}
        if not decoder.eof:
            return {'valid': False, 'length': len(content), 'sha256': None, 'limit_exceeded': False}
        digest = hashlib.sha256(content).hexdigest()
        return {'valid': len(content) == data['expected_length'] and digest == data['expected_sha256'], 'length': len(content), 'sha256': digest, 'limit_exceeded': False}
    except (ValueError, zlib.error):
        return {'valid': False, 'length': 0, 'sha256': None, 'limit_exceeded': False}

import base64,zlib,re
compressed = Path('staging/inputs/delivery.zlib').read_bytes()
contract=json.loads(Path('inputs/unpack-contract.json').read_text(encoding='utf-8'))
if not 0<=contract['max_bytes']<=10000000 or contract['expected_length']<0 or not re.fullmatch('[0-9a-f]{64}',contract['expected_sha256']):raise ValueError('Invalid bounded unpack contract')
core=_bounded_compressed_artifact_acceptance_primitive({**contract,'compressed_base64':base64.b64encode(compressed).decode('ascii')});out=Path('out');out.mkdir(exist_ok=True)
decision='ACCEPT' if core['valid'] else 'REJECT BYTE LIMIT' if core['limit_exceeded'] else 'REJECT CORRUPTION OR CONTRACT MISMATCH'
if core['valid']:(out/'accepted-artifact.bin').write_bytes(zlib.decompress(compressed))
(out/'unpack-status.txt').write_text(decision+'\n',encoding='utf-8')
with (out/'unpack-review.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['compressed_bytes','observed_length','expected_length','byte_cap','sha256','limit_exceeded','accepted']);w.writerow([len(compressed),core['length'],contract['expected_length'],contract['max_bytes'],core['sha256'],core['limit_exceeded'],core['valid']])
(out/'acceptance-review.md').write_text(f"# Compressed delivery review\n\n{decision}\n\nObserved bytes: {core['length']}; cap: {contract['max_bytes']}\n\nAccepted bytes are released only after complete-stream, length and digest checks. No partial payload is a deliverable.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
