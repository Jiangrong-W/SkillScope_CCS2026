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

def numeric(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError('non-finite numerical input')
    return number

def solve(data):
    tokens = data['initial_tokens']
    previous = 0
    accepted, balances = ([], [])
    for request in data['requests']:
        time = request['time']
        if time < previous:
            raise ValueError('Requests must be time ordered')
        tokens = min(data['capacity'], tokens + (time - previous) * data['refill_rate'])
        permitted = tokens >= request['cost']
        if permitted:
            tokens -= request['cost']
        accepted.append(permitted)
        balances.append(tokens)
        previous = time
    return {'accepted': accepted, 'token_balance_history': balances}

def load_capture(path):
    rows=read_csv(path);p=json.loads(Path('inputs/rate-policy.json').read_text())
    requests=[{'time':numeric(r['elapsed_seconds']),'cost':numeric(r['tokens'])} for r in rows]
    if p['capacity']<=0 or p['refill_rate']<0 or not 0<=p['initial_tokens']<=p['capacity']: raise ValueError('invalid bucket policy')
    if any(r['time']<0 or r['cost']<0 for r in requests) or any(b['time']<a['time'] for a,b in zip(requests,requests[1:])): raise ValueError('negative or nonmonotonic arrival')
    return dict(p,requests=requests)

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    rows=[]
    for i,(req,allowed,balance) in enumerate(zip(data['requests'],result['accepted'],result['token_balance_history'])):
        retry=0 if allowed else 'never' if req['cost']>data['capacity'] or not data['refill_rate'] else (req['cost']-balance)/data['refill_rate']
        rows.append([i,req['time'],req['cost'],allowed,balance,retry])
    table(out/'admission-ledger.csv',['request','time','cost','admitted','balance','retry_after_seconds'],rows)
    (out/'rate-policy-review.md').write_text(f'# Rate-policy replay\nAdmitted {sum(result["accepted"])} of {len(rows)} requests.\nRetry guidance assumes no intervening requests. No traffic was sent; this is an offline policy simulation.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Replay a rate policy over recorded request arrivals and produce an admission ledger plus earliest-retry guidance for rejected requests.');ap.add_argument('action',choices=['replay']);ap.add_argument('--arrivals',type=Path,default=Path('staging/inputs/request-arrivals.csv'));args=_workflow_arguments(ap, argv, ['replay', '--arrivals', 'staging/inputs/request-arrivals.csv'])
    try:
        data=load_capture(args.arrivals);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
