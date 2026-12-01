def solve(data):
    import heapq
    n=data['n'];seq=data['sequence'];degree=[1]*n
    for v in seq:degree[v]+=1
    leaves=[v for v in range(n) if degree[v]==1];heapq.heapify(leaves);out=[]
    for v in seq:
        u=heapq.heappop(leaves);out.append(sorted([u,v]));degree[u]-=1;degree[v]-=1
        if degree[v]==1:heapq.heappush(leaves,v)
    out.append(sorted([heapq.heappop(leaves),heapq.heappop(leaves)]));return sorted(out)
