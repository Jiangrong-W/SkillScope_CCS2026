"""Audit distinct sensitive-value diversity within supplied quasi-identifier groups and deliver a release-review ledger."""
import csv
import json
from pathlib import Path

def _group_sensitive_diversity_review_primitive(data):
    groups = {}
    for record in data['records']:
        groups.setdefault(record['quasi'], set()).add(record['sensitive'])
    counts = {key: len(values) for key, values in sorted(groups.items())}
    return {'groups': counts, 'violating_groups': [key for key, count in counts.items() if count < data['l']]}

with Path('staging/inputs/grouped-records.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['quasi','sensitive']:raise ValueError('Group diversity schema mismatch')
    records=list(reader)
level=int(Path('inputs/diversity-level.txt').read_text(encoding='utf-8'))
if level<1:raise ValueError('Diversity level must be positive')
core=_group_sensitive_diversity_review_primitive({'records':records,'l':level});out=Path('out');out.mkdir(exist_ok=True)
with (out/'group-diversity.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['group','observations','distinct_sensitive_values','required','decision'])
    w.writerows((name,sum(r['quasi']==name for r in records),count,level,'hold' if name in core['violating_groups'] else 'threshold-met') for name,count in core['groups'].items())
decision='NO POPULATION' if not records else 'HOLD VIOLATING GROUPS' if core['violating_groups'] else 'DISTINCT-VALUE THRESHOLD MET'
(out/'release-diversity-review.md').write_text(f"# Sensitive-value diversity review\n\n{decision}\n\nViolating groups: {core['violating_groups']}\n\nInspect group-diversity.csv. Repetition does not add distinct diversity and this threshold is not a comprehensive release guarantee.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
