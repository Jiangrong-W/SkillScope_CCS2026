def solve(data):
    from itertools import product
    domains=data['domains'];keys=sorted(domains);out=[]
    def matches(rule,context):return all(context.get(k)==v for k,v in rule.items())
    for values in product(*(sorted(domains[k]) for k in keys)):
        context=dict(zip(keys,values))
        if any(matches(r,context) for r in data['allow']) and any(matches(r,context) for r in data['deny']):out.append(context)
    return out
