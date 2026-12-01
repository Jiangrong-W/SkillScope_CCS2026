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
    clocks, messages = ({}, {})
    timestamps = []
    for event in data['events']:
        process = event['process']
        current = clocks.get(process, 0)
        if event['type'] == 'receive':
            if event['message'] not in messages:
                raise ValueError('Receive precedes send')
            current = max(current, messages[event['message']])
        current += 1
        clocks[process] = current
        if event['type'] == 'send':
            messages[event['message']] = current
        timestamps.append(current)
    return {'timestamps': timestamps, 'final_process_clocks': dict(sorted(clocks.items()))}

def load_capture(path):
    rows=read_csv(path);events=[];sent=set();received=set()
    for r in rows:
        e={'process':r['process'],'type':r['type']}
        if not e['process'] or e['type'] not in ('local','send','receive'): raise ValueError('unknown event type or empty process')
        if e['type']!='local':
            e['message']=r['message']
            if not e['message'] or (e['type']=='send' and e['message'] in sent) or (e['type']=='receive' and (e['message'] not in sent or e['message'] in received)): raise ValueError('message link missing or duplicate')
            (sent if e['type']=='send' else received).add(e['message'])
        events.append(e)
    return {'events':events}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    table(out/'stamped-events.csv',['index','process','event','message','logical_timestamp'],[(i,e['process'],e['type'],e.get('message',''),t) for i,(e,t) in enumerate(zip(data['events'],result['timestamps']))])
    import json as quote
    lines=['digraph messages {'];send={};last={}
    for i,e in enumerate(data['events']):
        lines.append(f'n{i} [label={quote.dumps(e["process"]+":"+str(result["timestamps"][i]))}];')
        if e['process'] in last: lines.append(f'n{last[e["process"]]} -> n{i} [label="process"];')
        last[e['process']]=i
        if e['type']=='send': send[e['message']]=i
        elif e['type']=='receive': lines.append(f'n{send[e["message"]]} -> n{i} [label={quote.dumps(e["message"])}];')
    (out/'message-links.dot').write_text('\n'.join(lines+['}']))
    (out/'ordering-review.md').write_text('# Logical-order reconstruction\nFinal process clocks: '+json.dumps(result['final_process_clocks'])+'\nA lower timestamp is necessary but not sufficient for causal precedence. Unreceived sends remain visible in the event log.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Reconstruct a distributed event log with Lamport timestamps, preserving send/receive links and documenting the limits of the inferred ordering.');ap.add_argument('action',choices=['reconstruct']);ap.add_argument('--events',type=Path,default=Path('staging/inputs/distributed-events.csv'));args=_workflow_arguments(ap, argv, ['reconstruct', '--events', 'staging/inputs/distributed-events.csv'])
    try:
        data=load_capture(args.events);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
