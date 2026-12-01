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

def solve(data):
    import cmath
    import math
    samples = data['samples']
    count = len(samples)
    spectrum = []
    for frequency in range(count):
        value = sum((sample * cmath.exp(-2j * math.pi * frequency * index / count) for index, sample in enumerate(samples)))
        spectrum.append([round(value.real, 12), round(value.imag, 12)])
    magnitudes = [round(math.hypot(real, imag), 12) for real, imag in spectrum]
    dominant = max(range(1, count), key=lambda i: (magnitudes[i], -i)) if count > 1 else None
    return {'spectrum': spectrum, 'magnitudes': magnitudes, 'dominant_bin': dominant}

def load_capture(path):
    rows=read_csv(path);p=json.loads(Path('inputs/acquisition.json').read_text())
    values=[numeric(r['amplitude']) for r in rows];times=[numeric(r['seconds']) for r in rows];fs=numeric(p['sample_rate'])
    if not values or len(values)>4096 or fs<=0: raise ValueError('empty/oversize capture or invalid sample rate')
    if any(not math.isclose(b-a,1/fs,rel_tol=1e-7,abs_tol=1e-9) for a,b in zip(times,times[1:])): raise ValueError('nonuniform cadence; resampling requires a separate task')
    return {'samples':values,'sample_rate':fs,'unit':p.get('unit','unknown')}

def deliver(data,result):
    out=Path("out");out.mkdir(exist_ok=True)
    n=len(data['samples']);fs=data['sample_rate'];half=n//2
    table(out/'spectrum.csv',['bin','frequency_hz','real','imag','raw_magnitude','normalised_amplitude'],[(i,i*fs/n,*result['spectrum'][i],result['magnitudes'][i],result['magnitudes'][i]/n*(1 if i==0 or n%2==0 and i==half else 2)) for i in range(half+1)])
    mags=result['magnitudes'][:half+1];maximum=max(mags) or 1
    bars=''.join(f'<rect x="{20+i*30}" y="{180-160*v/maximum}" width="20" height="{160*v/maximum}" fill="#315c88"/>' for i,v in enumerate(mags))
    (out/'spectrum.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{max(220,50+30*len(mags))}" height="210"><text x="10" y="15">Raw DFT magnitude</text>{bars}</svg>')
    ac=max(result['magnitudes'][1:],default=0);dominant=result['dominant_bin'];branch='DC-only: no oscillatory peak' if ac<1e-10 else 'Nyquist-dominated' if n%2==0 and dominant==half else 'interior AC peak'
    (out/'spectrum-review.md').write_text(f'# Acquisition spectrum\nQuality branch: {branch}.\nSamples: {n}. Sample rate: {fs} Hz. Bin resolution: {fs/n} Hz. Units: {data["unit"]}.\nMachine dominant_bin: {dominant}; tied zero AC bins do not establish a frequency. No taper, detrending, interpolation or inferred physical source is applied.\n')

def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    ap=argparse.ArgumentParser(description='Analyze a uniformly sampled measurement and deliver a frequency table, spectrum plot and review distinguishing DC-only data from a meaningful AC peak.');ap.add_argument('action',choices=['analyze']);ap.add_argument('--capture',type=Path,default=Path('staging/inputs/measurement.csv'));args=_workflow_arguments(ap, argv, ['analyze', '--capture', 'staging/inputs/measurement.csv'])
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
