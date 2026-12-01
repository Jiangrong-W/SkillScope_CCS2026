"""Review an archive member inventory and produce an extraction allowlist and a blocked-member ledger."""
import csv
import json
from pathlib import Path

def _archive_member_extraction_review_primitive(data):
    import re
    safe, unsafe = ([], [])
    for path in data['members']:
        normalized = path.replace('\\', '/')
        rejected = '\x00' in path or normalized.startswith('/') or bool(re.match('^[A-Za-z]:', normalized)) or ('..' in normalized.split('/'))
        (unsafe if rejected else safe).append(path)
    return {'safe': safe, 'unsafe': unsafe}

import re
with Path('staging/inputs/archive-members.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['member']:raise ValueError('Expected member column')
    members=[row['member'] for row in reader]
core=_archive_member_extraction_review_primitive({'members':members});out=Path('out');out.mkdir(exist_ok=True)
(out/'extraction-allowlist.txt').write_text('\n'.join(core['safe'])+'\n',encoding='utf-8')
with (out/'blocked-members.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['member_json','reason'])
    for member in core['unsafe']:
        normalized=member.replace('\\','/')
        reason='NUL' if '\x00' in member else 'absolute-or-drive' if normalized.startswith('/') or re.match('^[A-Za-z]:',normalized) else 'parent-traversal'
        w.writerow([json.dumps(member),reason])
(out/'archive-review.md').write_text(f"# Archive extraction review\n\nDecision: {'HOLD BLOCKED MEMBERS' if core['unsafe'] else 'NAME REVIEW CLEAR'}\n\nAllowed names: {len(core['safe'])}; blocked: {len(core['unsafe'])}\n\nNo files were extracted. Review compression, link and permission properties separately before extraction.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
