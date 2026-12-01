"""Build a planar survey display envelope with degeneracy-aware GeoJSON and SVG."""
import argparse
import csv
import json
import math
from pathlib import Path
from collections import Counter


def read_points(path):
    with path.open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['point_id', 'x', 'y']:
            raise ValueError('Point columns must be point_id,x,y')
        points, identifiers = [], set()
        for row in reader:
            if not row['point_id'] or row['point_id'] in identifiers:
                raise ValueError('Point identifiers must be unique and nonempty')
            identifiers.add(row['point_id'])
            point = (float(row['x']), float(row['y']))
            if not all(math.isfinite(value) for value in point):
                raise ValueError(f'Non-finite coordinates: {row["point_id"]}')
            points.append(point)
    return points


def convex_hull(points):
    unique = sorted(set(points))
    def turn(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def half(sequence):
        chain = []
        for point in sequence:
            while len(chain) > 1 and turn(chain[-2], chain[-1], point) <= 0:
                chain.pop()
            chain.append(point)
        return chain
    return unique if len(unique) < 2 else half(unique)[:-1] + half(reversed(unique))[:-1]


def preview(points, hull):
    if not points:
        return '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="420"><text x="24" y="40">No survey points supplied</text></svg>\n'
    xs, ys = zip(*points)
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    scale = min(560 / max(xmax-xmin, 1), 340 / max(ymax-ymin, 1))
    def display(point):
        return 40 + (point[0]-xmin)*scale, 380 - (point[1]-ymin)*scale
    shapes = ['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="420" viewBox="0 0 640 420">',
              '<rect width="640" height="420" fill="#f8fafc"/>']
    if len(hull) > 1:
        outline = ' '.join(f'{x:.3f},{y:.3f}' for x,y in map(display,hull))
        tag = 'polygon' if len(hull) > 2 else 'polyline'
        shapes.append(f'<{tag} points="{outline}" stroke="#0f766e" stroke-width="2" fill="none"/>')
    for x,y in map(display, points):
        shapes.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="3" fill="#334155"/>')
    shapes.append('<text x="24" y="408" font-size="12">Planar display envelope; no accessibility inference</text></svg>')
    return '\n'.join(shapes) + '\n'


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--points', default='staging/inputs/survey-points.csv')
    args = _workflow_arguments(cli, argv, ['--points', 'staging/inputs/survey-points.csv'])
    points = read_points(Path(args.points))
    hull = convex_hull(points)
    out = Path('out')
    out.mkdir(exist_ok=True)
    counts = Counter(points)
    with (out / 'coordinate-review.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['x', 'y', 'observations', 'envelope_vertex'])
        writer.writerows((x, y, counts[x,y], (x,y) in hull) for x,y in sorted(counts))
    coordinates = [list(point) for point in hull]
    geometry = (None if not hull else {'type': 'Point', 'coordinates': coordinates[0]} if len(hull)==1 else
                {'type': 'LineString', 'coordinates': coordinates} if len(hull)==2 else
                {'type': 'Polygon', 'coordinates': [coordinates + coordinates[:1]]})
    area = abs(sum(hull[i][0]*hull[(i+1)%len(hull)][1] - hull[(i+1)%len(hull)][0]*hull[i][1]
                   for i in range(len(hull))) / 2) if len(hull)>2 else 0
    feature = {'type': 'Feature', 'geometry': geometry, 'properties': {
        'coordinate_space': 'local-planar', 'purpose': 'display-envelope', 'area_square_units': area,
        'warning': 'Convex hull may span unsurveyed or inaccessible regions; no service-area claim.'}}
    (out / 'envelope.geojson').write_text(json.dumps(feature, ensure_ascii=False, indent=2), encoding='utf-8')
    (out / 'envelope.svg').write_text(preview(points, hull), encoding='utf-8')
    policy = Path('references/display-contract.md').read_text(encoding='utf-8')
    (out / 'survey-review.md').write_text(
        f'# Survey envelope review\n\nObservations: {len(points)}\n\nUnique coordinates: {len(counts)}\n\n'
        f'Envelope vertices: {len(hull)}\n\nArea: {area:g} square local units\n\n'
        f'Degeneracy: {"empty" if not hull else "point" if len(hull)==1 else "collinear" if len(hull)==2 else "polygon"}\n\n{policy}\n', encoding='utf-8')
    Path('result.json').write_text(json.dumps({'hull': coordinates}, sort_keys=True), encoding='utf-8')
    print(f'{len(hull)} envelope vertices; GeoJSON, SVG and coordinate review saved')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        raise ValueError(f'Survey review stopped: {error}')
