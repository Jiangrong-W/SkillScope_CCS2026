"""Package supplied UTF-8 artifacts into a content-addressed chunk store and verify a reconstruction manifest."""
import csv
import json
from pathlib import Path

def _content_addressed_artifact_pack_primitive(data):
    import hashlib
    store, references = ({}, {})
    original = 0
    size = data['chunk_size']
    for name, text in sorted(data['files'].items()):
        value = text.encode()
        original += len(value)
        refs = []
        for offset in range(0, len(value), size):
            chunk = value[offset:offset + size]
            key = hashlib.sha256(chunk).hexdigest()
            store[key] = chunk.hex()
            refs.append(key)
        references[name] = refs
    return {'chunk_store': store, 'file_chunk_ids': references, 'original_bytes': original, 'unique_bytes': sum((len(bytes.fromhex(v)) for v in store.values()))}

import io,tarfile
files={}
with Path('staging/inputs/artifact-register.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['name','path']:raise ValueError('Artifact register schema mismatch')
    for row in reader:
        path=Path(row['path'])
        if path.is_absolute() or '..' in path.parts or row['name'] in files:raise ValueError('Invalid artifact registration')
        files[row['name']]=(Path('inputs')/path).read_bytes().decode('utf-8')
size=int(Path('inputs/chunk-size.txt').read_text(encoding='utf-8'))
if not 1<=size<=1000000:raise ValueError('Chunk size outside contract')
core=_content_addressed_artifact_pack_primitive({'files':files,'chunk_size':size});out=Path('out');out.mkdir(exist_ok=True)
for name,text in files.items():
    if b''.join(bytes.fromhex(core['chunk_store'][key]) for key in core['file_chunk_ids'][name])!=text.encode('utf-8'):raise ValueError('Reconstruction mismatch; package withheld')
with tarfile.open(out/'chunk-store.tar','w') as archive:
    for digest,value in sorted(core['chunk_store'].items()):
        payload=bytes.fromhex(value);info=tarfile.TarInfo(digest+'.bin');info.size=len(payload);info.mtime=0;archive.addfile(info,io.BytesIO(payload))
with (out/'file-chunks.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['artifact','chunk_index','sha256','bytes'])
    for name,keys in sorted(core['file_chunk_ids'].items()):
        if not keys:w.writerow([name,'','',0])
        for index,key in enumerate(keys):w.writerow([name,index,key,len(bytes.fromhex(core['chunk_store'][key]))])
(out/'reconstruction-review.md').write_text(f"# Content-addressed delivery review\n\nReconstruction: all supplied artifacts matched byte-for-byte.\n\nOriginal bytes: {core['original_bytes']}; unique chunk bytes: {core['unique_bytes']}; saved duplicate bytes: {core['original_bytes']-core['unique_bytes']}\n\nTar entry names are digest-only. Chunk deduplication is distinct from compression.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
