"""Compare group sensitive distributions with the supplied population and document threshold-based release holds."""
import csv
import json
from pathlib import Path

def _ordered_distribution_release_review_primitive(data):
    from collections import Counter
    values = data['ordered_values']
    overall = Counter((record['value'] for record in data['records']))
    total = len(data['records'])
    groups = {}
    for record in data['records']:
        groups.setdefault(record['group'], []).append(record['value'])
    distances = {}
    for name, entries in sorted(groups.items()):
        group = Counter(entries)
        group_cdf, overall_cdf, distance = (0, 0, 0)
        for value in values[:-1]:
            group_cdf += group[value] / len(entries)
            overall_cdf += overall[value] / total
            distance += abs(group_cdf - overall_cdf)
        distances[name] = distance / max(1, len(values) - 1)
    return {'group_distances': distances, 'violating_groups': [name for name, distance in distances.items() if distance > data['threshold']]}

with Path('staging/inputs/group-values.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['group','value_json']:raise ValueError('Distribution schema mismatch')
    records=[{'group':r['group'],'value':json.loads(r['value_json'])} for r in reader]
values=json.loads(Path('inputs/ordered-domain.json').read_text(encoding='utf-8'));threshold=float(Path('inputs/distance-threshold.txt').read_text(encoding='utf-8'))
if len(set(values))!=len(values) or threshold<0 or any(r['value'] not in values for r in records):raise ValueError('Invalid ordered-domain release contract')
core=_ordered_distribution_release_review_primitive({'records':records,'ordered_values':values,'threshold':threshold});out=Path('out');out.mkdir(exist_ok=True)
with (out/'group-distances.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['group','observations','normalized_cdf_distance','threshold','hold'])
    w.writerows((group,sum(r['group']==group for r in records),distance,threshold,group in core['violating_groups']) for group,distance in core['group_distances'].items())
(out/'distribution-review.md').write_text(f"# Ordered distribution review\n\nPopulation observations: {len(records)}\n\nGroups held: {core['violating_groups']}\n\nThe distance uses the declared category order and equally weighted boundaries. Inspect group-distances.csv; matching this threshold does not establish broader privacy guarantees.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
