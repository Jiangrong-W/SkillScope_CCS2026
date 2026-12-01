def solve(data):
    import re
    out={}
    for doc,text in sorted(data['documents'].items()):
        for m in re.finditer(r'[A-Za-z0-9]+',text):out.setdefault(m.group().lower(),{}).setdefault(doc,[]).append(m.start())
    return {t:out[t] for t in sorted(out)}
