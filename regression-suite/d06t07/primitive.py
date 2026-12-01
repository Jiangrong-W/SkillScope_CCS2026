def solve(data):
    import re
    values=data['variables'];memo={};active=set();errors={};out={}
    def expand(n):
        if n in memo:return memo[n]
        if n in active:raise ValueError('cycle')
        if n not in values:raise ValueError('undefined')
        active.add(n)
        try:result=re.sub(r'\$\{([A-Za-z_][A-Za-z0-9_]*)\}',lambda m:expand(m.group(1)),values[n])
        finally:active.remove(n)
        memo[n]=result;return result
    for n in data['requested']:
        try:out[n]=expand(n)
        except ValueError as e:errors[n]=str(e)
    return {'values':out,'errors':errors}
