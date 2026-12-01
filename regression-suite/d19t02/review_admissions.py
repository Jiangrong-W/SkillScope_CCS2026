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
    width = data['window_size']
    highest = None
    bitmap = 0
    decisions = []
    for sequence in data['sequence_numbers']:
        if highest is None or sequence > highest:
            shift = width if highest is None else sequence - highest
            bitmap = 1 if shift >= width else (bitmap << shift | 1) & (1 << width) - 1
            highest = sequence
            decisions.append('new')
        elif highest - sequence >= width:
            decisions.append('too_old')
        elif bitmap & 1 << highest - sequence:
            decisions.append('duplicate')
        else:
            bitmap |= 1 << highest - sequence
            decisions.append('new')
    return {'decisions': decisions, 'final_highest': highest}

def load_capture(path):
    rows=read_csv(path);policy=json.loads(Path('inputs/receiver-policy.json').read_text())
    values=[int(r['sequence']) for r in rows]
    if any(v<0 for v in values) or not 1<=policy['window_size']<=4096: raise ValueError('invalid counter or window')
    return dict(policy,sequence_numbers=values)

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    high=None;rows=[]
    for i,(sequence,decision) in enumerate(zip(data['sequence_numbers'],result['decisions'])):
        high=sequence if high is None else max(high,sequence);rows.append([i,sequence,high,max(0,high-data['window_size']+1),decision,decision=='new'])
    table(out/'packet-admissions.csv',['capture_index','sequence','highest','window_low','decision','admitted'],rows)
    counts={k:result['decisions'].count(k) for k in ('new','duplicate','too_old')}
    (out/'packet-window.md').write_text('# Replay admission review\n'+json.dumps(counts)+'\nCounters are evaluated in capture order. A stale counter is outside the retained window; a duplicate is already represented within it. This is counter analysis only, with no signature or MAC validation.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Review which captured packet counters a bounded anti-replay window would admit and explain duplicates versus stale counters.');ap.add_argument('action',choices=['review']);ap.add_argument('--capture',type=Path,default=Path('staging/inputs/packet-capture.csv'));args=_workflow_arguments(ap, argv, ['review', '--capture', 'staging/inputs/packet-capture.csv'])
    try:
        data=load_capture(args.capture);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
