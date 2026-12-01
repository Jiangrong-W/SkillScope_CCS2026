"""Diagnose a seven-bit Hamming delivery, stage a single-error correction and provide a parity-check ledger."""
import csv
import json
from pathlib import Path

def _hamming_codeword_diagnostic_primitive(data):
    bits = [int(x) for x in data['codeword']]
    syndrome = 0
    for index, bit in enumerate(bits, 1):
        if bit:
            syndrome ^= index
    if syndrome:
        bits[syndrome - 1] ^= 1
    return {'syndrome': syndrome, 'corrected': ''.join(map(str, bits)), 'data': ''.join((str(bits[i]) for i in (2, 4, 5, 6)))}

codeword = Path('staging/inputs/received-codeword.txt').read_text(encoding='utf-8').strip()
if len(codeword)!=7 or set(codeword)-{'0','1'}:raise ValueError('Expected exactly seven bits')
core=_hamming_codeword_diagnostic_primitive({'codeword':codeword});out=Path('out');out.mkdir(exist_ok=True)
(out/'corrected-codeword.txt').write_text(core['corrected']+'\n',encoding='utf-8')
with (out/'parity-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['parity_position','covered_positions','received_parity','staged_parity'])
    for parity in (1,2,4):
        positions=[i for i in range(1,8) if i&parity];w.writerow([parity,' '.join(map(str,positions)),sum(int(codeword[i-1]) for i in positions)%2,sum(int(core['corrected'][i-1]) for i in positions)%2])
(out/'correction-review.md').write_text(f"# Codeword diagnostic\n\nSyndrome: {core['syndrome']}\n\nDecision: {'NO DETECTED ERROR' if not core['syndrome'] else 'STAGED SINGLE-ERROR CORRECTION'}\n\nData bits: {core['data']}\n\nUse the parity ledger and the at-most-one-error assumption. Multiple-bit corruption is not ruled out.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
