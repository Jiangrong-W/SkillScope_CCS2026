def solve(data):
    import hashlib,json
    targets=data['targets'];memo={};active=set()
    def key(n):
        if n in memo:return memo[n]
        if n in active:raise ValueError('cycle')
        active.add(n);t=targets[n];obj={'source':t['source'],'flags':t['flags'],'deps':[key(d) for d in t['deps']]}
        digest=hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest();active.remove(n);memo[n]=digest;return digest
    for n in sorted(targets):key(n)
    return {n:memo[n] for n in sorted(memo)}
