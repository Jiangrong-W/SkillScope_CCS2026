"""Review a symbolic permission policy and produce an ordered octal-mode change proposal without chmod on a real file."""
import csv
import json
from pathlib import Path

def _symbolic_permission_change_review_primitive(data):
    import re
    mode = int(data['mode'], 8)
    for clause in data['clauses']:
        match = re.fullmatch('([ugoa]*)([+=-])([rwx]*)', clause)
        if not match:
            raise ValueError('Unsupported symbolic clause')
        who, operator, permissions = match.groups()
        who = 'ugo' if not who or 'a' in who else who
        bits = sum(({'r': 4, 'w': 2, 'x': 1}[p] for p in set(permissions)))
        for target in set(who):
            shift = {'u': 6, 'g': 3, 'o': 0}[target]
            mask = 7 << shift
            value = bits << shift
            if operator == '=':
                mode = mode & ~mask | value
            elif operator == '+':
                mode |= value
            else:
                mode &= ~value
    return {'mode': format(mode, '03o')}

mode = Path('staging/inputs/current-mode.txt').read_text(encoding='utf-8').strip()
if not mode or any(c not in '01234567' for c in mode) or int(mode,8)>0o777:raise ValueError('Supply a three-class octal mode without special bits')
clauses=[c for c in Path('inputs/permission-clauses.txt').read_text(encoding='utf-8').splitlines() if c]
core=_symbolic_permission_change_review_primitive({'mode':mode,'clauses':clauses});out=Path('out');out.mkdir(exist_ok=True)
with (out/'permission-steps.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['step','clause','before','after']);current=mode
    for i,clause in enumerate(clauses,1):
        following=_symbolic_permission_change_review_primitive({'mode':current,'clauses':[clause]})['mode'];w.writerow([i,clause,current,following]);current=following
(out/'permission-proposal.txt').write_text('Proposed octal mode: '+core['mode']+'\nTarget path has not been supplied; no chmod executed.\n',encoding='utf-8')
added=int(core['mode'],8)&~int(mode,8)
(out/'permission-review.md').write_text(f"# Permission proposal review\n\nMode: {mode} → {core['mode']}\n\nNew world-write bit: {bool(added&2)}; newly executable bits: {oct(added&0o111)}\n\nInspect permission-steps.csv and identify the intended target before a separate chmod task. ACLs, umask and special-bit policies are not represented.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
