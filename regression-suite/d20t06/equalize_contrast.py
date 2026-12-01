import argparse,csv,json,math,sys
from pathlib import Path

def table(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)

def pgm(path):
    text = path.read_text(encoding='ascii')
    tokens = ' '.join((line.split('#')[0] for line in text.splitlines())).split()
    if len(tokens) < 4 or tokens[0] != 'P2':
        raise ValueError('only ASCII P2 PGM supported')
    width, height, maximum = map(int, tokens[1:4])
    values = list(map(int, tokens[4:]))
    if width < 1 or height < 1 or maximum != 255 or (len(values) != width * height) or any((v < 0 or v > 255 for v in values)):
        raise ValueError('invalid PGM dimensions/range')
    return [values[y * width:(y + 1) * width] for y in range(height)]

def write_pgm(path, rows):
    path.write_text('P2\n' + f'{len(rows[0])} {len(rows)}\n255\n' + '\n'.join((' '.join((str(int(v)) for v in row)) for row in rows)) + '\n', encoding='ascii')

def solve(data):
    from collections import Counter
    image = data['image']
    histogram = Counter((value for row in image for value in row))
    total = sum(histogram.values())
    first = histogram[min(histogram)]
    cumulative = 0
    mapping = {}
    for value, count in sorted(histogram.items()):
        cumulative += count
        mapping[value] = value if total == first else round((cumulative - first) * 255 / (total - first))
    return {'equalized_image': [[mapping[value] for value in row] for row in image], 'lookup_table': {str(value): new for value, new in mapping.items()}}

def load_capture(path):
    return {'image':pgm(path)}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    from collections import Counter
    before=Counter(v for row in data['image'] for v in row);after=Counter(v for row in result['equalized_image'] for v in row)
    write_pgm(out/'equalized.pgm',result['equalized_image']);table(out/'transfer.csv',['input_gray','output_gray'],sorted((int(k),v) for k,v in result['lookup_table'].items()))
    table(out/'histogram-comparison.csv',['gray','before','after'],[(v,before[v],after[v]) for v in sorted(before.keys()|after.keys())])
    (out/'contrast-review.md').write_text(f'# Contrast transfer\nOccupied input levels: {len(before)}; output levels: {len(after)}.\nConstant-image branch: {len(before)==1}.\nCDF minimum excludes empty dark levels. Python nearest-even rounding is used at half gray steps. Contrast modification is not a quantitative calibration.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Create a contrast-adjusted PGM from a supplied grayscale capture and deliver the exact transfer function and histogram review.');ap.add_argument('action',choices=['equalize']);ap.add_argument('--image',type=Path,default=Path('staging/inputs/low-contrast.pgm'));args=_workflow_arguments(ap, argv, ['equalize', '--image', 'staging/inputs/low-contrast.pgm'])
    try:
        data=load_capture(args.image);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
