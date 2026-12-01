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

def solve(data):
    import math
    counts = {}
    for y, row in enumerate(data['edges']):
        for x, value in enumerate(row):
            if not value:
                continue
            for theta in data['theta_degrees']:
                angle = math.radians(theta)
                rho = round(x * math.cos(angle) + y * math.sin(angle))
                counts[theta, rho] = counts.get((theta, rho), 0) + 1
    if not counts:
        return {'accumulator': {}, 'peak': None}
    theta, rho = min(counts, key=lambda key: (-counts[key], key))
    return {'accumulator': {str(angle) + ':' + str(radius): votes for (angle, radius), votes in sorted(counts.items())}, 'peak': {'theta': theta, 'rho': rho, 'votes': counts[theta, rho]}}

def load_capture(path):
    edges=matrix(path);angles=json.loads(Path('inputs/angle-grid.json').read_text())
    if any(v not in (0,1) for r in edges for v in r) or not angles['theta_degrees']: raise ValueError('nonbinary edge map or empty angle grid')
    if any(not math.isfinite(v) for v in angles['theta_degrees']): raise ValueError('nonfinite angle')
    return dict(angles,edges=edges)

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    table(out/'accumulator.csv',['theta','rho','votes'],[(key.split(':')[0],key.split(':')[1],v) for key,v in sorted(result['accumulator'].items())])
    rows=data['edges'];h,w=len(rows),len(rows[0]);peak=result['peak'];cells=''.join(f'<rect x="{x*20}" y="{y*20}" width="20" height="20" fill="{("black" if v else "white")}"/>' for y,row in enumerate(rows) for x,v in enumerate(row))
    if peak:
        angle=math.radians(peak['theta']);cs,sn=math.cos(angle),math.sin(angle);rho=peak['rho'];pts=[]
        for x in (0,w-1):
            if abs(sn)>1e-10:
                y=(rho-x*cs)/sn
                if -1e-9<=y<=h-1+1e-9: pts.append((x,min(h-1,max(0,y))))
        for y in (0,h-1):
            if abs(cs)>1e-10:
                x=(rho-y*sn)/cs
                if -1e-9<=x<=w-1+1e-9: pts.append((min(w-1,max(0,x)),y))
        unique=[]
        for point in pts:
            if not any(math.isclose(point[0],p[0],abs_tol=1e-9) and math.isclose(point[1],p[1],abs_tol=1e-9) for p in unique): unique.append(point)
        if len(unique)>=2:
            a,b=max(((a,b) for i,a in enumerate(unique) for b in unique[i+1:]),key=lambda pair:(pair[0][0]-pair[1][0])**2+(pair[0][1]-pair[1][1])**2)
            cells+=f'<line x1="{a[0]*20+10}" y1="{a[1]*20+10}" x2="{b[0]*20+10}" y2="{b[1]*20+10}" stroke="red" stroke-width="2"/>'
        elif unique:
            cells+=f'<circle cx="{unique[0][0]*20+10}" cy="{unique[0][1]*20+10}" r="3" fill="red"/>'
    (out/'line-overlay.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*20}" height="{h*20}">{cells}</svg>')
    ties=sum(v==peak['votes'] for v in result['accumulator'].values()) if peak else 0
    (out/'line-review.md').write_text(f'# Line-vote inspection\nPeak: {json.dumps(peak)}. Tied peak bins: {ties}.\nA tie or single supporting pixel is weak evidence. Integer rho and the angle grid limit resolution; no connected-line segment is inferred.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Inspect line evidence in a binary edge map across the supplied angle grid and deliver the accumulator, peak overlay and ambiguity review.');ap.add_argument('action',choices=['vote']);ap.add_argument('--edges',type=Path,default=Path('staging/inputs/edge-map.csv'));args=_workflow_arguments(ap, argv, ['vote', '--edges', 'staging/inputs/edge-map.csv'])
    try:
        data=load_capture(args.edges);result=solve(data);deliver(data,result)
        Path('result.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (ValueError,KeyError,IndexError,OSError) as exc:
        print('INPUT/WORKFLOW ERROR: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__ == "__main__":
    _workflow_status = main()
    if _workflow_status not in (None, 0):
        raise ValueError("Workflow failed; see its diagnostic output")
