def solve(data):
    deps=data['dependencies'];duration=data['durations'];memo={};active=set()
    def visit(n):
        if n in memo:return memo[n]
        if n in active:raise ValueError('cycle')
        active.add(n);candidates=[visit(d) for d in deps.get(n,[])];best=min(candidates,key=lambda p:(-p[0],p[1])) if candidates else (0,[])
        result=(best[0]+duration[n],best[1]+[n]);active.remove(n);memo[n]=result;return result
    for n in sorted(duration):visit(n)
    best=min(memo.values(),key=lambda p:(-p[0],p[1])) if memo else (0,[])
    return {'makespan':best[0],'critical_path':best[1],'finish_times':{n:memo[n][0] for n in sorted(memo)}}
