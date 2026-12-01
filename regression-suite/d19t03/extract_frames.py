import argparse,csv,json,math,sys
from pathlib import Path

def table(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)

def solve(data):
    raw = bytes.fromhex(data['stream_hex'])
    cursor = 0
    frames = []
    error = None
    while cursor + 2 <= len(raw):
        length = int.from_bytes(raw[cursor:cursor + 2], 'big')
        if length > data['max_frame_length']:
            error = 'frame_length_exceeds_limit'
            break
        if cursor + 2 + length > len(raw):
            break
        frames.append(raw[cursor + 2:cursor + 2 + length].hex())
        cursor += 2 + length
    return {'frames_hex': frames, 'remaining_hex': raw[cursor:].hex(), 'error': error}

def load_capture(path):
    blob=path.read_bytes();policy=json.loads(Path('inputs/frame-policy.json').read_text())
    if not 0<=policy['max_frame_length']<=65535: raise ValueError('invalid frame limit')
    return dict(policy,stream_hex=blob.hex())

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    offset=0;rows=[]
    for i,payload in enumerate(result['frames_hex']):
        size=len(bytes.fromhex(payload));rows.append([i,offset,offset+2,size]);offset+=2+size
    table(out/'frame-index.csv',['frame','header_offset','payload_offset','payload_bytes'],rows)
    (out/'extracted-frames.json').write_text(json.dumps([{'frame':i,'hex':v} for i,v in enumerate(result['frames_hex'])],indent=2))
    tail=bytes.fromhex(result['remaining_hex']);(out/'tail.bin').write_bytes(tail)
    if offset+len(tail)!=len(bytes.fromhex(data['stream_hex'])): raise ValueError('capture byte accounting failed')
    reason=result['error'] or ('partial capture; append more bytes' if tail else 'capture fully consumed')
    (out/'framing-review.md').write_text(f'# Capture framing\nComplete frames: {len(rows)}. Residual bytes: {len(tail)}.\nDisposition: {reason}.\nA zero-length frame still consumes its two-byte header.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Extract complete two-byte-length-prefixed frames from an offline capture, preserve an incomplete tail, and flag a declared frame above the allowed size.');ap.add_argument('action',choices=['extract']);ap.add_argument('--capture',type=Path,default=Path('staging/inputs/capture.bin'));args=_workflow_arguments(ap, argv, ['extract', '--capture', 'staging/inputs/capture.bin'])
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
