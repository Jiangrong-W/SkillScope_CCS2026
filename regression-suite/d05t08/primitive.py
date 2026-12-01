def solve(data):
    from itertools import combinations
    edges={frozenset((a,b)) for a,b in data['edges']};tri=[]
    for a,b,c in combinations(sorted(data['nodes']),3):
        if all(frozenset(p) in edges for p in [(a,b),(a,c),(b,c)]):tri.append([a,b,c])
    return {'triangles':tri,'count':len(tri)}
