def solve(data):
    exports=data['exports'];out=[]
    def select(value):
        if isinstance(value,str):return value
        for c in data['conditions']+['default']:
            if c in value:return select(value[c])
        return None
    for path in data['subpaths']:
        if path in exports:out.append(select(exports[path]));continue
        choices=[]
        for key,value in exports.items():
            if '*' not in key:continue
            prefix,suffix=key.split('*',1)
            if path.startswith(prefix) and path.endswith(suffix) and len(path)>=len(prefix)+len(suffix):choices.append((-len(prefix),-len(suffix),key,value,path[len(prefix):len(path)-len(suffix) if suffix else None]))
        if not choices:out.append(None);continue
        _,_,key,value,capture=min(choices);target=select(value);out.append(target.replace('*',capture) if target is not None else None)
    return out
