def solve(data):
    import fnmatch
    ignored=[];included=[]
    for path in data['paths']:
        state=False
        for raw in data['patterns']:
            if not raw or raw.startswith('#'):continue
            include=raw.startswith('!');pattern=raw[1:] if include else raw
            if pattern.endswith('/'):
                p=pattern.rstrip('/');matched=any(fnmatch.fnmatchcase(part,p) for part in path.split('/')[:-1])
            elif '/' in pattern:matched=fnmatch.fnmatchcase(path,pattern.lstrip('/'))
            else:matched=any(fnmatch.fnmatchcase(part,pattern) for part in path.split('/'))
            if matched:state=not include
        (ignored if state else included).append(path)
    return {'ignored':ignored,'included':included}
