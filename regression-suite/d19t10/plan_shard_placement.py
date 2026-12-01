import argparse,csv,json,math,sys
from pathlib import Path

def read_csv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError('missing CSV header')
        return list(reader)

def table(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)

def solve(data):
    import hashlib
    nodes = sorted(data['nodes'])
    assignments = {}
    counts = {node: 0 for node in nodes}
    for key in data['keys']:
        owner = max(nodes, key=lambda node: (hashlib.sha256((key + ':' + node).encode()).digest(), node))
        assignments[key] = owner
        counts[owner] += 1
    return {'assignments': assignments, 'node_counts': counts}

def load_capture(path):
    keys=path.read_text().splitlines();nodes=[r['node'] for r in read_csv(Path('inputs/shards.csv'))]
    if not nodes or len(set(nodes))!=len(nodes) or any(not n for n in nodes): raise ValueError('empty or duplicate shard inventory')
    if any(not k for k in keys) or len(set(keys))!=len(keys): raise ValueError('empty or duplicate object key')
    return {'keys':keys,'nodes':nodes}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    table(out/'placement.csv',['key','node'],result['assignments'].items())
    table(out/'distribution.csv',['node','object_count'],result['node_counts'].items())
    prior={r['key']:r['node'] for r in read_csv(Path('inputs/previous-placement.csv'))} if Path('inputs/previous-placement.csv').exists() else {}
    moved=[(k,prior.get(k,''),owner,'new' if k not in prior else 'moved') for k,owner in result['assignments'].items() if prior.get(k)!=owner]
    table(out/'moved.csv',['key','previous_node','proposed_node','reason'],moved)
    (out/'placement-review.md').write_text(f'# Shard placement proposal\nObjects: {len(data["keys"])}. Nodes: {len(data["nodes"])}. Changed/new placements: {len(moved)}.\nNo data was moved. SHA256 scores use exact key and node spelling; renaming a node changes placement.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Plan deterministic object placement across the supplied shard inventory and deliver assignment and balance reports without moving any objects.');ap.add_argument('action',choices=['plan']);ap.add_argument('--keys',type=Path,default=Path('staging/inputs/object-keys.txt'));args=_workflow_arguments(ap, argv, ['plan', '--keys', 'staging/inputs/object-keys.txt'])
    try:
        data=load_capture(args.keys);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
