def solve(data):
    import copy
    def merge(old,new):
        if not isinstance(new,dict):return copy.deepcopy(new)
        result=copy.deepcopy(old) if isinstance(old,dict) else {}
        for k,v in new.items():
            if v is None:result.pop(k,None)
            elif isinstance(v,dict):result[k]=merge(result.get(k),v)
            else:result[k]=copy.deepcopy(v)
        return result
    result={}
    for layer in data['layers']:result=merge(result,layer)
    return result
