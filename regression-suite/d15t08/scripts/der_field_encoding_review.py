"""Parse a delivered DER subset and produce a typed field tree and offset-specific canonical-encoding review."""
import csv
import json
from pathlib import Path

def _der_field_encoding_review_primitive(data):
    raw = bytes.fromhex(data['artifact_hex'])
    errors = []
    names = {2: 'INTEGER', 3: 'BITSTRING', 4: 'OCTETSTRING', 12: 'UTF8STRING', 48: 'SEQUENCE'}

    def parse(start, end):
        nodes, cursor = ([], start)
        while cursor < end:
            offset = cursor
            if cursor + 2 > end:
                errors.append({'offset': offset, 'error': 'truncated_header'})
                break
            tag, length = (raw[cursor], raw[cursor + 1])
            cursor += 2
            if length & 128:
                count = length & 127
                if count == 0 or cursor + count > end:
                    errors.append({'offset': offset, 'error': 'invalid_length'})
                    break
                value = raw[cursor:cursor + count]
                length = int.from_bytes(value, 'big')
                if value[0] == 0 or length < 128:
                    errors.append({'offset': offset, 'error': 'non_minimal_length'})
                cursor += count
            if cursor + length > end:
                errors.append({'offset': offset, 'error': 'truncated_content'})
                break
            value = raw[cursor:cursor + length]
            name = names.get(tag, 'UNKNOWN')
            if tag == 48:
                decoded = parse(cursor, cursor + length)
            elif tag == 2:
                if not value:
                    errors.append({'offset': offset, 'error': 'empty_integer'})
                elif len(value) > 1 and (value[0] == 0 and value[1] < 128 or (value[0] == 255 and value[1] >= 128)):
                    errors.append({'offset': offset, 'error': 'non_minimal_integer'})
                decoded = int.from_bytes(value, 'big', signed=True)
            elif tag == 12:
                try:
                    decoded = value.decode('utf-8')
                except UnicodeDecodeError:
                    decoded = value.hex()
                    errors.append({'offset': offset, 'error': 'invalid_utf8'})
            elif tag == 3:
                if not value or value[0] > 7 or (len(value) == 1 and value[0]) or (len(value) > 1 and value[0] and value[-1] & (1 << value[0]) - 1):
                    errors.append({'offset': offset, 'error': 'invalid_bitstring'})
                decoded = {'unused_bits': value[0] if value else None, 'hex': value[1:].hex()}
            else:
                decoded = value.hex()
                if tag not in names:
                    errors.append({'offset': offset, 'error': 'unsupported_tag'})
            nodes.append({'type': name, 'offset': offset, 'value': decoded})
            cursor += length
        return nodes
    ast = parse(0, len(raw))
    return {'valid': not errors, 'ast': ast, 'errors': errors}

artifact = Path('staging/inputs/delivery.der').read_bytes()
if len(artifact)>1000000:raise ValueError('DER delivery exceeds bounded review size')
core=_der_field_encoding_review_primitive({'artifact_hex':artifact.hex()});out=Path('out');out.mkdir(exist_ok=True)
(out/'typed-fields.json').write_text(json.dumps(core['ast'],ensure_ascii=False,indent=2),encoding='utf-8')
def fields(nodes,depth=0):
    for node in nodes:
        yield (node['offset'],depth,node['type'],json.dumps(node['value'],ensure_ascii=False))
        if node['type']=='SEQUENCE':yield from fields(node['value'],depth+1)
with (out/'field-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['byte_offset','depth','type','value_json']);w.writerows(fields(core['ast']))
with (out/'encoding-errors.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['byte_offset','error']);w.writerows((e['offset'],e['error']) for e in core['errors'])
(out/'encoding-review.md').write_text(f"# DER encoding review\n\nDecision: {'SUPPORTED SUBSET CANONICAL' if core['valid'] else 'HOLD ENCODING'}\n\nDelivered bytes: {len(artifact)}; errors: {len(core['errors'])}\n\nUse field offsets for inspection. No schema, publisher identity or certificate chain was validated and no bytes were rewritten.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
