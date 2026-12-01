def solve(data):
    providers={}
    for obj in data['objects']:
        for s in set(obj['exports']):providers.setdefault(s,[]).append(obj['name'])
    resolved={};missing=set();ambiguous={}
    for obj in data['objects']:
        r={}
        for s in sorted(set(obj['imports'])):
            ps=sorted(providers.get(s,[]))
            if len(ps)==1:r[s]=ps[0]
            elif not ps:missing.add(s)
            else:ambiguous[s]=ps
        resolved[obj['name']]=r
    return {'resolved':resolved,'missing':sorted(missing),'ambiguous':ambiguous}
