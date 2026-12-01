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
    values = [[float(value) for value in row] for row in data['image']]
    height, width = (len(values), len(values[0]))
    output = [[0] * width for _ in range(height)]
    for y in range(height):
        for x in range(width):
            previous = values[y][x]
            quantized = 255 if previous >= data['threshold'] else 0
            output[y][x] = int(quantized != 0)
            error = previous - quantized
            for dy, dx, weight in ((0, 1, 7 / 16), (1, -1, 3 / 16), (1, 0, 5 / 16), (1, 1, 1 / 16)):
                yy, xx = (y + dy, x + dx)
                if 0 <= yy < height and 0 <= xx < width:
                    values[yy][xx] += error * weight
    return {'binary_image': output}

def load_capture(path):
    image=pgm(path);p=json.loads(Path('inputs/print-policy.json').read_text())
    if not 0<=p['threshold']<=255: raise ValueError('invalid print threshold')
    return dict(p,image=image)

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    mask=result['binary_image'];image=data['image'];total=len(mask)*len(mask[0]);white=sum(map(sum,mask));direct=sum(v>=data['threshold'] for row in image for v in row)
    write_pgm(out/'proof.pgm',[[255*v for v in row] for row in mask]);table(out/'proof-comparison.csv',['method','white_pixels','white_fraction'],[['direct threshold',direct,direct/total],['error diffusion',white,white/total]])
    errors=[[image[y][x]-255*mask[y][x] for x in range(len(mask[0]))] for y in range(len(mask))];svg_grid(out/'error-preview.svg',errors,signed=True)
    (out/'print-review.md').write_text(f'# Monochrome proof\nWhite fraction: {white/total}; source mean normalized gray: {sum(map(sum,image))/total/255}.\nFinite-image boundaries discard error that would travel outside the raster. Local threshold decisions may differ from the original pixel because of propagated error.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Produce a monochrome print proof using deterministic error diffusion and compare its tone coverage with direct thresholding.');ap.add_argument('action',choices=['proof']);ap.add_argument('--image',type=Path,default=Path('staging/inputs/print-gray.pgm'));args=_workflow_arguments(ap, argv, ['proof', '--image', 'staging/inputs/print-gray.pgm'])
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
