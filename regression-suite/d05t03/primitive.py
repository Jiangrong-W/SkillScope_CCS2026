def solve(data):
    adj={n:[] for n in data['nodes']}
    for i,(a,b) in enumerate(data['edges']):adj[a].append((b,i));adj[b].append((a,i))
    seen={};low={};out=[]
    def dfs(v,parent_edge):
        seen[v]=low[v]=len(seen)
        for w,e in sorted(adj[v]):
            if e==parent_edge:continue
            if w not in seen:
                dfs(w,e);low[v]=min(low[v],low[w])
                if low[w]>seen[v]:out.append(sorted([v,w]))
            else:low[v]=min(low[v],seen[w])
    for n in sorted(adj):
        if n not in seen:dfs(n,-1)
    return sorted(out)
