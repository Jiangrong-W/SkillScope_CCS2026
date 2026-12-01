def solve(data):
    from collections import deque
    caps={};res={n:{} for n in data['nodes']}
    for a,b,c in data['edges']:caps[a,b]=caps.get((a,b),0)+c;res[a][b]=res[a].get(b,0)+c;res[b].setdefault(a,0)
    s,t=data['source'],data['sink'];total=0
    while True:
        parent={s:None};q=deque([s])
        while q and t not in parent:
            a=q.popleft()
            for b in sorted(res[a]):
                if res[a][b]>0 and b not in parent:parent[b]=a;q.append(b)
        if t not in parent:break
        v=t;amount=float('inf')
        while parent[v] is not None:a=parent[v];amount=min(amount,res[a][v]);v=a
        v=t
        while parent[v] is not None:a=parent[v];res[a][v]-=amount;res[v][a]+=amount;v=a
        total+=amount
    # Residual capacities encode net flow across an opposing pair. Remove
    # opposing circulation to obtain a nonnegative feasible decomposition.
    # Repeated input edges share the summed capacity in caps[(a,b)].
    return {'max_flow':total,'edge_flows':[{'u':a,'v':b,'flow':max(0,c-res[a][b])} for (a,b),c in sorted(caps.items())]}
