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
    values = [value for row in image for value in row]
    histogram = Counter(values)
    total = len(values)
    overall = sum(values)
    lower_count, lower_sum = (0, 0)
    best = -1
    threshold = min(values)
    for value in range(256):
        lower_count += histogram[value]
        lower_sum += value * histogram[value]
        upper_count = total - lower_count
        if not lower_count or not upper_count:
            continue
        difference = lower_sum / lower_count - (overall - lower_sum) / upper_count
        variance = lower_count * upper_count * difference * difference
        if variance > best + 1e-12:
            best = variance
            threshold = value
    return {'threshold': threshold, 'binary_image': [[int(value > threshold) for value in row] for row in image]}

def load_capture(path):
    return {'image':pgm(path)}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    from collections import Counter
    image=data['image'];hist=Counter(v for row in image for v in row);mask=result['binary_image'];coverage=sum(map(sum,mask))/(len(mask)*len(mask[0]))
    write_pgm(out/'foreground.pgm',[[255*v for v in r] for r in mask]);table(out/'intensity-histogram.csv',['gray','count'],sorted(hist.items()))
    branch='uniform scene; no supported split' if len(hist)==1 else 'global split proposed; confirm foreground polarity'
    (out/'segmentation-review.md').write_text(f'# Threshold proposal\nThreshold: {result["threshold"]}; foreground fraction: {coverage}.\nReview: {branch}.\nForeground uses strictly-greater comparison. Global histogram separation does not imply spatial correctness.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Propose a global foreground mask for a grayscale micrograph and deliver threshold, histogram and review for degenerate or ambiguous scenes.');ap.add_argument('action',choices=['segment']);ap.add_argument('--image',type=Path,default=Path('staging/inputs/micrograph.pgm'));args=_workflow_arguments(ap, argv, ['segment', '--image', 'staging/inputs/micrograph.pgm'])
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
