import argparse,csv,json,math,sys
from pathlib import Path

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

def matrix(path):
    with path.open(encoding='utf-8', newline='') as stream:
        rows = [[numeric(v) for v in r] for r in csv.reader(stream)]
    if not rows or not rows[0] or any((len(r) != len(rows[0]) for r in rows)):
        raise ValueError('empty or ragged raster')
    return rows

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
    image = data['image']
    ll, lh, hl, hh = ([], [], [], [])
    for row in range(0, len(image), 2):
        bands = [[], [], [], []]
        for column in range(0, len(image[0]), 2):
            a, b = image[row][column:column + 2]
            c, d = image[row + 1][column:column + 2]
            for band, value in zip(bands, ((a + b + c + d) / 4, (a - b + c - d) / 4, (a + b - c - d) / 4, (a - b - c + d) / 4)):
                band.append(value)
        for target, band in zip((ll, lh, hl, hh), bands):
            target.append(band)
    return {'LL': ll, 'LH': lh, 'HL': hl, 'HH': hh}

def load_capture(path):
    image=matrix(path)
    if len(image)%2 or len(image[0])%2: raise ValueError('Haar requires even grid dimensions')
    return {'image':image}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    for name in ('LL','LH','HL','HH'): table(out/(name+'.csv'),['x'+str(i) for i in range(len(result[name][0]))],result[name])
    residual=0.0
    for y in range(len(result['LL'])):
        for x in range(len(result['LL'][0])):
            a,b,c,d=(result[name][y][x] for name in ('LL','LH','HL','HH'))
            restored=[a+b+c+d,a-b+c-d,a+b-c-d,a-b-c+d];original=[*data['image'][2*y][2*x:2*x+2],*data['image'][2*y+1][2*x:2*x+2]]
            residual=max(residual,max(abs(u-v) for u,v in zip(restored,original)))
    if residual>1e-9: raise ValueError('inverse reconstruction check failed')
    svg_grid(out/'detail-preview.svg',result['HH'],signed=True)
    energy={name:sum(v*v for row in result[name] for v in row) for name in result}
    (out/'subband-review.md').write_text('# Haar texture review\nMaximum reconstruction error: '+str(residual)+'.\nSubband squared-coefficient totals: '+json.dumps(energy)+'.\nThis averaging convention is not orthonormal; coefficient totals are not directly the original signal energy.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Decompose an even-sized numeric texture grid into Haar subbands and deliver coefficients plus a reconstruction check and signed detail visualisation.');ap.add_argument('action',choices=['decompose']);ap.add_argument('--grid',type=Path,default=Path('staging/inputs/texture-grid.csv'));args=_workflow_arguments(ap, argv, ['decompose', '--grid', 'staging/inputs/texture-grid.csv'])
    try:
        data=load_capture(args.grid);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
