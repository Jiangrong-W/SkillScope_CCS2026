def solve(data):
    import copy
    names=data['columns'];renames=data['renames'];errors=[]
    for old in sorted(renames):
        if old not in names:errors.append('missing:'+old)
    new=[renames.get(n,n) for n in names]
    for n in sorted(set(new)):
        if new.count(n)>1:errors.append('collision:'+n)
    valid=not errors;mapping=renames if valid else {};fks=copy.deepcopy(data['foreign_keys'])
    for fk in fks:fk['columns']=[mapping.get(c,c) for c in fk['columns']]
    return {'valid':valid,'columns':new if valid else names,'primary_key':[mapping.get(c,c) for c in data['primary_key']],'foreign_keys':fks,'errors':errors}
