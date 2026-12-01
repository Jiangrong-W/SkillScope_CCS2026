"""Compare supplied ZIP local and central index exports and produce a bounded-range discrepancy handover."""
import csv
import json
from pathlib import Path

def _zip_index_consistency_review_primitive(data):
    errors = []
    tables = []
    for side in ['local', 'central']:
        table = {}
        for entry in data[side]:
            if entry['name'] in table:
                errors.append('duplicate_' + side + ':' + entry['name'])
            table[entry['name']] = entry
        tables.append(table)
    local, central = tables
    for name in sorted(set(local) | set(central)):
        if name not in local:
            errors.append('missing_local:' + name)
        elif name not in central:
            errors.append('missing_central:' + name)
        else:
            for field in ['offset', 'size', 'crc']:
                if local[name][field] != central[name][field]:
                    errors.append('mismatch:' + name + ':' + field)
    ranges = []
    for name, entry in sorted(local.items()):
        start, length = (entry['offset'], entry['size'])
        if start < 0 or length < 0 or start + length > data['archive_size']:
            errors.append('out_of_bounds:' + name)
        elif length:
            ranges.append((start, start + length, name))
    for index, (start, end, name) in enumerate(ranges):
        for other_start, other_end, other_name in ranges[index + 1:]:
            if max(start, other_start) < min(end, other_end):
                errors.append('overlap:' + ':'.join(sorted([name, other_name])))
    return {'valid': not errors, 'errors': sorted(errors)}

def read_index(path):
    with path.open(newline='',encoding='utf-8') as stream:
        reader=csv.DictReader(stream)
        if reader.fieldnames!=['name','offset','size','crc']:raise ValueError('Index schema mismatch')
        return [{'name':r['name'],**{key:int(r[key]) for key in ('offset','size','crc')}} for r in reader]
local = read_index(Path('staging/inputs/local-index.csv'))
central=read_index(Path('inputs/central-index.csv'));size=int(Path('inputs/archive-size.txt').read_text(encoding='utf-8'))
if size<0:raise ValueError('Archive size must be nonnegative')
core=_zip_index_consistency_review_primitive({'local':local,'central':central,'archive_size':size});out=Path('out');out.mkdir(exist_ok=True)
with (out/'index-errors.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['error_code','details']);w.writerows((e.split(':',1)[0],e.split(':',1)[1]) for e in core['errors'])
with (out/'member-ranges.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['side','member','start','length','end','declared_crc']);w.writerows((side,r['name'],r['offset'],r['size'],r['offset']+r['size'],r['crc']) for side,rows in [('local',local),('central',central)] for r in rows)
(out/'archive-index-review.md').write_text(f"# ZIP index review\n\nDecision: {'INDEX METADATA CONSISTENT' if core['valid'] else 'HOLD INCONSISTENT INDEXES'}\n\nArchive extent: {size}; discrepancies: {len(core['errors'])}\n\nNo archive payload was unpacked or hashed. Inspect index-errors.csv and member-ranges.csv before a separate archive verification task.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
