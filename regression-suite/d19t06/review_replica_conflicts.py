import argparse,csv,json,math,sys
from pathlib import Path

def table(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)

def solve(data):
    relations = []
    for left, right in data['clock_pairs']:
        if len(left) != len(right):
            raise ValueError('Clock dimensions differ')
        before = all((a <= b for a, b in zip(left, right)))
        after = all((a >= b for a, b in zip(left, right)))
        relations.append('equal' if before and after else 'before' if before else 'after' if after else 'concurrent')
    return {'relations': relations}

def load_capture(path):
    pairs=[json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    for p in pairs:
        if len(p['left'])!=len(p['right']) or any(type(v) is not int or v<0 for v in p['left']+p['right']): raise ValueError('invalid vector clock dimensions/components')
    return {'clock_pairs':[[p['left'],p['right']] for p in pairs]}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    table(out/'causal-pairs.csv',['pair','left','right','relation','route'],[(i,json.dumps(a),json.dumps(b),r,'manual merge' if r=='concurrent' else 'no change' if r=='equal' else 'fast-forward') for i,((a,b),r) in enumerate(zip(data['clock_pairs'],result['relations']))])
    table(out/'merge-queue.csv',['pair','reason'],[(i,'concurrent revisions; neither dominates') for i,r in enumerate(result['relations']) if r=='concurrent'])
    (out/'replica-review.md').write_text(f'# Replica review\nConcurrent pairs: {result["relations"].count("concurrent")}.\nEmpty vectors compare equal. Vector ordering is causal and cannot establish elapsed time.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Classify replica revision pairs by vector-clock causality and produce a conflict-review queue instead of inventing a winner for concurrent revisions.');ap.add_argument('action',choices=['classify']);ap.add_argument('--pairs',type=Path,default=Path('staging/inputs/replica-clock-pairs.ndjson'));args=_workflow_arguments(ap, argv, ['classify', '--pairs', 'staging/inputs/replica-clock-pairs.ndjson'])
    try:
        data=load_capture(args.pairs);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
