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
    state = data['initial_state']
    history = [state]
    invalid = None
    for index, event in enumerate(data['events']):
        destination = data['transitions'].get(state, {}).get(event)
        if destination is None:
            invalid = index
            break
        state = destination
        history.append(state)
    return {'valid': invalid is None, 'accepted': invalid is None and state in data['accepting_states'], 'state_history': history, 'first_invalid_index': invalid}

def load_capture(path):
    events=read_csv(path)
    contract=json.loads(Path('inputs/session-contract.json').read_text())
    if [int(r['ordinal']) for r in events]!=list(range(len(events))): raise ValueError('event order has gaps or duplicates')
    transitions=contract['transitions'];known=set(transitions)|{s for v in transitions.values() for s in v.values()}
    if contract['initial_state'] not in known: raise ValueError('unknown initial state')
    if not set(contract['accepting_states'])<=known: raise ValueError('unknown accepting state')
    return dict(contract,events=[r['event'] for r in events])

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    history=result['state_history'];bad=result['first_invalid_index']
    table(out/'state-timeline.csv',['ordinal','event','state_before','state_after','status'],[(i,e,history[i] if i<len(history) else '',history[i+1] if i+1<len(history) else '', 'illegal' if i==bad else 'unconsumed' if bad is not None and i>bad else 'valid') for i,e in enumerate(data['events'])])
    verdict='complete' if result['accepted'] else 'illegal transition' if not result['valid'] else 'legal but incomplete'
    (out/'session-review.md').write_text(f'# Session review\nVerdict: {verdict}.\nTerminal state: {history[-1]}.\nFirst invalid event index: {bad}.\nReview the producer at the first illegal event; do not infer a lost handshake from a non-accepting terminal state.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Audit a connection session against its transition contract and deliver the first actionable protocol violation with a replay timeline.');ap.add_argument('action',choices=['audit']);ap.add_argument('--events',type=Path,default=Path('staging/inputs/session-events.csv'));args=_workflow_arguments(ap, argv, ['audit', '--events', 'staging/inputs/session-events.csv'])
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
