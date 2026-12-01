"""Validate a TAP test stream and produce a protocol ledger distinguishing malformed evidence from ordinary test failure."""
import csv
import json
from pathlib import Path

def _tap_stream_integrity_review_primitive(data):
    import re
    plan = None
    numbers = []
    bailout = None
    valid = True
    last = 0
    for line in data['tap'].splitlines():
        m = re.match('^1\\.\\.(\\d+)(?:\\s+#.*)?$', line)
        if m:
            if plan is not None:
                valid = False
            plan = int(m.group(1))
            continue
        m = re.match('^Bail out!\\s*(.*)$', line, re.I)
        if m:
            bailout = m.group(1)
            valid = False
            break
        m = re.match('^(?:not )?ok(?:\\s+(\\d+))?(?:\\s.*)?$', line)
        if m:
            number = int(m.group(1)) if m.group(1) else last + 1
            numbers.append(number)
            last = number
        elif line and (not line.startswith(('#', 'TAP version', ' '))):
            valid = False
    duplicates = sorted((n for n in set(numbers) if numbers.count(n) > 1))
    missing = sorted(set(range(1, (plan or 0) + 1)) - set(numbers))
    valid = valid and plan is not None and (not duplicates) and (not missing) and all((1 <= n <= plan for n in numbers))
    return {'valid': valid, 'plan': plan, 'duplicates': duplicates, 'missing': missing, 'bailout': bailout}

import re
tap = Path('staging/inputs/test-run.tap').read_text(encoding='utf-8')
for line in tap.splitlines():
    match=re.match(r'^1\.\.(\d+)',line)
    if match and int(match.group(1))>50000:raise ValueError('Plan exceeds review limit')
core=_tap_stream_integrity_review_primitive({'tap':tap})
out=Path('out');out.mkdir(exist_ok=True)
not_ok=sum(line.startswith('not ok') for line in tap.splitlines())
with (out/'tap-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['line','record_type','captured_text'])
    for number,line in enumerate(tap.splitlines(),1):
        kind='plan' if line.startswith('1..') else 'bailout' if line.lower().startswith('bail out!') else 'test-failure' if line.startswith('not ok') else 'test-pass' if line.startswith('ok') else 'diagnostic-or-header'
        w.writerow([number,kind,line])
decision='PROTOCOL VALID; TEST FAILURES PRESENT' if core['valid'] and not_ok else 'PROTOCOL VALID' if core['valid'] else 'EVIDENCE INVALID'
(out/'protocol-review.md').write_text(f"# TAP capture review\n\n{decision}\n\nPlan: {core['plan']}\n\nDuplicate IDs: {core['duplicates']}\n\nMissing IDs: {core['missing']}\n\nBailout: {core['bailout']}\n\nProtocol validity does not mean tests passed. Review the captured ledger before rerunning.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
