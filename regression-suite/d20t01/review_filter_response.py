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

def svg_grid(path, rows, signed=False):
    height, width = (len(rows), len(rows[0]))
    scale = max(1, max((abs(v) for row in rows for v in row)))
    cells = []
    for y, row in enumerate(rows):
        for x, v in enumerate(row):
            level = int(255 * abs(v) / scale)
            color = f'rgb({level},0,0)' if signed and v < 0 else f'rgb({level},{level},{level})'
            cells.append(f'<rect x="{x * 20}" y="{y * 20}" width="20" height="20" fill="{color}"/>')
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width * 20}" height="{height * 20}" viewBox="0 0 {width * 20} {height * 20}">' + ''.join(cells) + '</svg>', encoding='utf-8')

def solve(data):
    signal, kernel = (data['signal'], data['kernel'])
    result = [0] * (len(signal) + len(kernel) - 1)
    for i, value in enumerate(signal):
        for j, coefficient in enumerate(kernel):
            result[i + j] += value * coefficient
    return {'convolution': result}

def load_capture(path):
    signal=[numeric(r['sample']) for r in read_csv(path)];taps=[numeric(r['coefficient']) for r in read_csv(Path('inputs/coefficients.csv'))]
    if not signal or not taps: raise ValueError('empty signal or filter')
    return {'signal':signal,'kernel':taps}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    values=result['convolution']
    if len(values)!=len(data['signal'])+len(data['kernel'])-1: raise ValueError('convolution length mismatch')
    table(out/'filtered-signal.csv',['sample_index','amplitude'],enumerate(values))
    svg_grid(out/'response.svg',[values],signed=True)
    symmetric=all(math.isclose(a,b) for a,b in zip(data['kernel'],reversed(data['kernel'])))
    delay=(len(data['kernel'])-1)/2 if symmetric else 'not inferred for asymmetric taps'
    (out/'filter-review.md').write_text(f'# FIR response\nDC gain: {sum(data["kernel"])}. Linear-phase delay: {delay}.\nFull response includes zero-padded start/end transients; signed SVG intensity encodes amplitude, with red negative samples. No sample-rate conversion is performed.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Apply the supplied finite impulse response to a recorded signal and deliver the full response with gain and boundary notes.');ap.add_argument('action',choices=['filter']);ap.add_argument('--signal',type=Path,default=Path('staging/inputs/signal.csv'));args=_workflow_arguments(ap, argv, ['filter', '--signal', 'staging/inputs/signal.csv'])
    try:
        data=load_capture(args.signal);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
