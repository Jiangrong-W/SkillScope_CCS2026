"""Stage a symbol relocation plan against a supplied byte image and deliver an overflow and bounds audit before any artifact use."""
import csv
import json
from pathlib import Path

def _relocation_image_staging_review_primitive(data):
    content = bytearray.fromhex(data['buffer_hex'])
    errors = []
    for index, relocation in enumerate(data['relocations']):
        offset, width = (relocation['offset'], relocation['width'])
        if relocation['symbol'] not in data['symbols']:
            errors.append({'index': index, 'error': 'unknown_symbol'})
            continue
        if offset < 0 or width < 1 or offset + width > len(content):
            errors.append({'index': index, 'error': 'bounds'})
            continue
        relative = relocation.get('pc_relative', False)
        value = data['symbols'][relocation['symbol']] + relocation.get('addend', 0)
        if relative:
            value -= data.get('base_address', 0) + offset
        lower, upper = (-2 ** (8 * width - 1), 2 ** (8 * width - 1) - 1) if relative else (0, 2 ** (8 * width) - 1)
        if not lower <= value <= upper:
            errors.append({'index': index, 'error': 'overflow'})
            continue
        content[offset:offset + width] = value.to_bytes(width, relocation.get('endian', 'little'), signed=relative)
    return {'patched_hex': content.hex(), 'errors': errors}

image = Path('staging/inputs/image.bin').read_bytes()
with Path('inputs/symbols.csv').open(newline='',encoding='utf-8') as stream:
    symbols={r['symbol']:int(r['address']) for r in csv.DictReader(stream)}
with Path('inputs/relocations.csv').open(newline='',encoding='utf-8') as stream:
    relocations=[]
    for r in csv.DictReader(stream):
        if r['endian'] not in {'little','big'} or r['pc_relative'] not in {'true','false'}:raise ValueError('Invalid relocation mode')
        relocations.append({**r,**{k:int(r[k]) for k in ('offset','width','addend')},'pc_relative':r['pc_relative']=='true'})
base=int(Path('inputs/base-address.txt').read_text(encoding='utf-8'))
core=_relocation_image_staging_review_primitive({'buffer_hex':image.hex(),'base_address':base,'symbols':symbols,'relocations':relocations});out=Path('out');out.mkdir(exist_ok=True)
(out/'staged-image.hex').write_text(core['patched_hex']+'\n',encoding='utf-8')
errors={e['index']:e['error'] for e in core['errors']}
with (out/'relocation-audit.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['index','offset','width','symbol','mode','status']);w.writerows((i,r['offset'],r['width'],r['symbol'],'pc-relative' if r['pc_relative'] else 'absolute',errors.get(i,'staged')) for i,r in enumerate(relocations))
(out/'image-staging-review.md').write_text(f"# Relocation staging review\n\nDecision: {'STAGING CLEAR' if not core['errors'] else 'HOLD PARTIAL IMAGE'}\n\nImage bytes: {len(image)}; failed relocations: {len(core['errors'])}\n\nThe hex image is a staged copy. It was not executed; inspect every failed relocation and any overlap policy before use.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
