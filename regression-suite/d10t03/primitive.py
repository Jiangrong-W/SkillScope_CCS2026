def solve(data):
    import re
    definitions={};kept=[]
    for line in data['markdown'].splitlines(keepends=True):
        m=re.match(r'^\[\^([^\]]+)\]:[ \t]*(.*?)(?:\r?\n)?$',line)
        if m:definitions[m.group(1)]=m.group(2)
        else:kept.append(line)
    unresolved=set()
    def expand(m):
        key=m.group(1)
        if key in definitions:return '('+definitions[key]+')'
        unresolved.add(key);return m.group(0)
    return {'text':re.sub(r'\[\^([^\]]+)\]',expand,''.join(kept)),'unresolved':sorted(unresolved)}
