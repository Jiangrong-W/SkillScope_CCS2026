def solve(data):
    from collections import deque
    adj={n:set() for n in data['nodes']}
    for a,b in data['edges']:adj[a].add(b);adj[b].add(a)
    colors={}
    for start in sorted(adj):
        if start in colors:continue
        colors[start]=0;q=deque([start])
        while q:
            a=q.popleft()
            for b in sorted(adj[a]):
                if b not in colors:colors[b]=1-colors[a];q.append(b)
                elif colors[b]==colors[a]:return {'bipartite':False,'colors':colors,'conflict':[a,b]}
    return {'bipartite':True,'colors':colors,'conflict':None}
