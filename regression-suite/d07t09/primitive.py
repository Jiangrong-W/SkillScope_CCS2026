def solve(data):
    enabled=set(data['enabled']);missing={}
    for f in sorted(enabled):
        absent=sorted(set(data['requires'].get(f,[]))-enabled)
        if absent:missing[f]=absent
    conflicts=sorted({tuple(sorted([a,b])) for a,b in data['excludes'] if a in enabled and b in enabled})
    return {'missing_requires':missing,'conflicts':[list(p) for p in conflicts]}
