"""Localize the last project-owned traceback frame and create an ownership-aware failure handover without opening source files."""
import csv
import json
from pathlib import Path

def _traceback_project_handover_primitive(data):
    import re, posixpath
    frame = None
    exception = None
    prefix = posixpath.normpath(data['project_prefix'])
    for line in data['traceback'].splitlines():
        m = re.match('\\s*File "([^"]+)", line (\\d+), in (.+)', line)
        if m:
            path = posixpath.normpath(m.group(1))
            if path == prefix or path.startswith(prefix.rstrip('/') + '/'):
                frame = {'file': m.group(1), 'line': int(m.group(2)), 'function': m.group(3)}
        elif line and (not line[0].isspace()):
            m = re.fullmatch('([\\w.]+)(?::.*)?', line)
            if m and m.group(1) not in ('Traceback', 'During'):
                exception = m.group(1)
    return {'frame': frame, 'exception': exception}

import re,posixpath
trace = Path('staging/inputs/failure-traceback.txt').read_text(encoding='utf-8')
prefix=Path('inputs/project-root.txt').read_text(encoding='utf-8').strip()
if not prefix or not prefix.startswith('/'):raise ValueError('Supply an absolute POSIX project ownership prefix')
core=_traceback_project_handover_primitive({'traceback':trace,'project_prefix':prefix})
out=Path('out');out.mkdir(exist_ok=True)
with (out/'project-frames.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['file','line','function','selected_last_frame'])
    for line in trace.splitlines():
        match=re.match(r'\s*File "([^"]+)", line (\d+), in (.+)',line)
        if match:
            normalized=posixpath.normpath(match.group(1));root=posixpath.normpath(prefix)
            if normalized==root or normalized.startswith(root.rstrip('/')+'/'):
                w.writerow([match.group(1),match.group(2),match.group(3),core['frame'] is not None and match.group(1)==core['frame']['file'] and int(match.group(2))==core['frame']['line']])
location='No project-owned frame found; obtain project capture and verify the ownership prefix.' if core['frame'] is None else f"Investigate {core['frame']['file']}:{core['frame']['line']} in {core['frame']['function']}"
(out/'failure-handover.md').write_text(f"# Failure ownership handover\n\nException: {core['exception'] or 'Unparsed'}\n\n{location}\n\nInspect project-frames.csv. External library frames and this lead do not establish root cause; no source paths were opened.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
