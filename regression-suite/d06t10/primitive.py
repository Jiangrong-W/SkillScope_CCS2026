def solve(data):
    aliases={};nodes={}
    for p in data['packages']:
        coordinate=p['name']+'@'+p['version'];aliases[p['id']]=coordinate;nodes[coordinate]={'coordinate':coordinate,'name':p['name'],'version':p['version']}
    edges=sorted({(aliases[a],aliases[b]) for a,b in data['edges']})
    return {'packages':[nodes[c] for c in sorted(nodes)],'edges':[list(e) for e in edges]}
