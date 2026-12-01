def solve(data):
    import heapq
    adj={n:[] for n in data['nodes']}
    for a,b,w in data['edges']:adj[a].append((b,w))
    source=data['source'];best={source:(0,(source,))};q=[(0,(source,),source)]
    while q:
        dist,path,v=heapq.heappop(q)
        if best.get(v)!=(dist,path):continue
        for w,cost in sorted(adj[v]):
            if w in path:continue
            new=(dist+cost,path+(w,))
            if w not in best or new<best[w]:best[w]=new;heapq.heappush(q,(new[0],new[1],w))
    return {'distances':{n:best[n][0] for n in sorted(best)},'paths':{n:list(best[n][1]) for n in sorted(best)}}
