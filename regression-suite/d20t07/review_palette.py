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
    pixels = []
    for red, green, blue in data['pixels']:
        r, g, b = (red / 255, green / 255, blue / 255)
        maximum, minimum = (max(r, g, b), min(r, g, b))
        spread = maximum - minimum
        if spread == 0:
            hue = 0.0
        elif maximum == r:
            hue = 60 * ((g - b) / spread % 6)
        elif maximum == g:
            hue = 60 * ((b - r) / spread + 2)
        else:
            hue = 60 * ((r - g) / spread + 4)
        pixels.append([hue, 0 if maximum == 0 else spread / maximum, maximum])
    return {'hsv_pixels': pixels}

def load_capture(path):
    rows=read_csv(path);pixels=[[int(r[k]) for k in ('red','green','blue')] for r in rows]
    if any(v<0 or v>255 for p in pixels for v in p): raise ValueError('RGB channels outside 8-bit range')
    return {'pixels':pixels,'labels':[r['label'] for r in rows]}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    import html
    table(out/'palette-hsv.csv',['label','hue_degrees','saturation','value','hue_valid'],[(label,*hsv,max(rgb)!=min(rgb)) for label,rgb,hsv in zip(data['labels'],data['pixels'],result['hsv_pixels'])])
    swatches=''.join(f'<rect x="5" y="{5+i*30}" width="35" height="20" fill="rgb{tuple(rgb)}"/><text x="48" y="{20+i*30}">{html.escape(label)}</text>' for i,(label,rgb) in enumerate(zip(data['labels'],data['pixels'])))
    (out/'palette-swatches.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="{max(30,len(data["pixels"])*30+10)}">{swatches}</svg>')
    count=sum(max(p)==min(p) for p in data['pixels'])
    (out/'color-review.md').write_text(f'# Palette color-space review\nAchromatic entries: {count}; their stored hue zero is a convention.\nThis is channel-coordinate conversion, not color-management or perceptual distance analysis.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Convert a labeled 8-bit RGB palette into HSV and provide a hue-review table that explicitly marks achromatic entries.');ap.add_argument('action',choices=['convert']);ap.add_argument('--palette',type=Path,default=Path('staging/inputs/palette.csv'));args=_workflow_arguments(ap, argv, ['convert', '--palette', 'staging/inputs/palette.csv'])
    try:
        data=load_capture(args.palette);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
