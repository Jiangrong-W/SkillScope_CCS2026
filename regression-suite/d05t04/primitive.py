def solve(data):
    import heapq
    adj={n:[] for n in data['nodes']}
    for i,(a,b) in enumerate(data['edges']):adj[a].append((b,i));adj[b].append((a,i))
    odds=sorted(n for n in adj if len(adj[n])%2)
    if len(odds) not in (0,2):return None
    active=sorted(n for n in adj if adj[n])
    if not active:return [min(adj)] if adj else []
    start=odds[0] if odds else active[0];used=set();stack=[start];out=[]
    for a in adj:heapq.heapify(adj[a])
    while stack:
        v=stack[-1]
        while adj[v] and adj[v][0][1] in used:heapq.heappop(adj[v])
        if not adj[v]:out.append(stack.pop())
        else:w,e=heapq.heappop(adj[v]);used.add(e);stack.append(w)
    return out[::-1] if len(used)==len(data['edges']) else None
