"""Compare baseline and current test inventories and produce a regression handover with removed-test evidence."""
import csv
import json
from pathlib import Path

def _test_regression_handover_primitive(data):
    baseline = data['baseline']
    current = data['current']
    return {'regressions': sorted((t for t in current if baseline.get(t) == 'pass' and current[t] == 'fail')), 'recoveries': sorted((t for t in current if baseline.get(t) == 'fail' and current[t] == 'pass')), 'new_failures': sorted((t for t in current if t not in baseline and current[t] == 'fail')), 'removed': sorted(set(baseline) - set(current))}

def read_snapshot(path):
    snapshot={}
    with path.open(newline='',encoding='utf-8') as stream:
        reader=csv.DictReader(stream)
        if reader.fieldnames!=['test','status']:raise ValueError('Expected test,status columns')
        for row in reader:
            if not row['test'] or row['test'] in snapshot or row['status'] not in {'pass','fail','skip'}:raise ValueError('Invalid or duplicate test record')
            snapshot[row['test']]=row['status']
    return snapshot
current = read_snapshot(Path('staging/inputs/current.csv'))
baseline=read_snapshot(Path('inputs/baseline.csv'))
core=_test_regression_handover_primitive({'baseline':baseline,'current':current})
out=Path('out');out.mkdir(exist_ok=True)
with (out/'test-changes.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['test','baseline','current','classification'])
    for test in sorted(set(baseline)|set(current)):
        category=next((k for k,values in core.items() if test in values),'stable' if baseline.get(test)==current.get(test) else 'other-status-change')
        w.writerow([test,baseline.get(test,'absent'),current.get(test,'absent'),category])
decision='HOLD' if core['regressions'] or core['new_failures'] else 'REVIEW REMOVALS' if core['removed'] else 'NO NEW FAILURES'
(out/'regression-handover.md').write_text('# Test regression handover\n\nDecision: '+decision+'\n\n'+'\n'.join(f"- {key}: {', '.join(values) or 'None'}" for key,values in core.items())+'\n\nInspect test-changes.csv; absent tests do not count as recoveries.\n',encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
