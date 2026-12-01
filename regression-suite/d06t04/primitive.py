def solve(data):
    import re
    def version(s):return tuple(int(x) for x in s.split('.'))
    def accepts(v,c):
        for op,s in re.findall(r'(>=|<=|==|>|<|=)?\s*(\d+\.\d+\.\d+)',c):
            w=version(s);valid={'>=':v>=w,'<=':v<=w,'>':v>w,'<':v<w,'==':v==w,'=':v==w,'':v==w}[op]
            if not valid:return False
        return True
    def search(chosen,requirements):
        for n,cs in requirements.items():
            if n in chosen and not all(accepts(version(chosen[n]['version']),c) for c in cs):return None
        pending=sorted(set(requirements)-set(chosen))
        if not pending:return {n:chosen[n]['version'] for n in sorted(chosen)}
        n=pending[0]
        for pkg in sorted(data['packages'].get(n,[]),key=lambda p:version(p['version']),reverse=True):
            if not all(accepts(version(pkg['version']),c) for c in requirements[n]):continue
            new={k:list(v) for k,v in requirements.items()}
            for dep,c in pkg.get('deps',{}).items():new.setdefault(dep,[]).append(c)
            result=search(dict(chosen,**{n:pkg}),new)
            if result is not None:return result
        return None
    return search({}, {n:[c] for n,c in data['roots'].items()})
