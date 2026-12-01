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
    base = 0
    outstanding, acked = (set(), set())
    results = []
    for event in data['events']:
        sequence = event['seq']
        if event['type'] == 'send':
            if sequence < base:
                results.append('old_sequence')
            elif sequence >= base + data['window_size']:
                results.append('window_full')
            elif sequence in outstanding or sequence in acked:
                results.append('duplicate_send')
            else:
                outstanding.add(sequence)
                results.append('sent')
        else:
            if sequence not in outstanding:
                results.append('unknown_ack')
                continue
            outstanding.remove(sequence)
            acked.add(sequence)
            while base in acked:
                acked.remove(base)
                base += 1
            results.append('acknowledged')
    return {'event_results': results, 'final_base': base, 'outstanding': sorted(outstanding)}

def load_capture(path):
    rows=read_csv(path);p=json.loads(Path('inputs/sender-policy.json').read_text())
    events=[{'type':r['type'],'seq':int(r['sequence'])} for r in rows]
    if p['window_size']<1 or any(e['type'] not in ('send','ack') or e['seq']<0 for e in events): raise ValueError('invalid sender event/policy')
    return dict(p,events=events)

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    table(out/'event-diagnosis.csv',['event','type','sequence','decision'],[(i,e['type'],e['seq'],r) for i,(e,r) in enumerate(zip(data['events'],result['event_results']))])
    table(out/'outstanding.csv',['sequence','action'],[(s,'await acknowledgement; review timeout policy separately') for s in result['outstanding']])
    (out/'sender-review.md').write_text(f'# Sender trace review\nBase: {result["final_base"]}. Window stalls: {result["event_results"].count("window_full")}. Unknown ACKs: {result["event_results"].count("unknown_ack")}.\nNo timeout or modular sequence wrap is simulated. A hole below an acknowledged packet holds the window base.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Diagnose selective-repeat sender behavior from an offline send/ack trace and distinguish window stalls, duplicate sends and unknown acknowledgements.');ap.add_argument('action',choices=['diagnose']);ap.add_argument('--trace',type=Path,default=Path('staging/inputs/transmission-log.csv'));args=_workflow_arguments(ap, argv, ['diagnose', '--trace', 'staging/inputs/transmission-log.csv'])
    try:
        data=load_capture(args.trace);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
