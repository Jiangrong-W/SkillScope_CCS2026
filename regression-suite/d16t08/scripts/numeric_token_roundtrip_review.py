"""Stage a reversible numeric-format transformation and produce an explicit roundtrip review for identifier migration testing."""
import csv
import json
from pathlib import Path

def _numeric_token_roundtrip_review_primitive(data):
    width = len(data['digits']) // 2
    modulus = 10 ** width
    left, right = (int(data['digits'][:width]), int(data['digits'][width:]))
    for key in data['round_keys']:
        left, right = (right, (left + (right + key) ** 3) % modulus)
    token = f'{left:0{width}d}{right:0{width}d}'
    for key in reversed(data['round_keys']):
        left, right = ((right - (left + key) ** 3) % modulus, left)
    return {'token': token, 'recovered_digits': f'{left:0{width}d}{right:0{width}d}'}

digits = Path('staging/inputs/identifier-digits.txt').read_text(encoding='utf-8').strip()
keys=[int(line) for line in Path('inputs/round-keys.txt').read_text(encoding='utf-8').splitlines() if line]
if not digits or len(digits)%2 or not digits.isascii() or not digits.isdigit() or len(digits)>100:raise ValueError('Expected bounded even-length ASCII decimal identifier')
core=_numeric_token_roundtrip_review_primitive({'digits':digits,'round_keys':keys});out=Path('out');out.mkdir(exist_ok=True)
(out/'staged-token.txt').write_text(core['token']+'\n',encoding='utf-8')
with (out/'round-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['round','output_width','roundtrip_matches'])
    for i in range(len(keys)+1):
        step=_numeric_token_roundtrip_review_primitive({'digits':digits,'round_keys':keys[:i]});w.writerow([i,len(step['token']),step['recovered_digits']==digits])
(out/'roundtrip-review.md').write_text(f"# Numeric migration roundtrip review\n\nRounds: {len(keys)}; preserved digits: {len(digits)}\n\nRoundtrip matches: {core['recovered_digits']==digits}\n\nThis bespoke transform is a test transformation, not a standardized secure FPE implementation. Round keys are not exported in this receipt.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
