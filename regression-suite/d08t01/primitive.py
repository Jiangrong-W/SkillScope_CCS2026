def solve(data):
    import copy
    parents=copy.deepcopy(data['parents']);children=copy.deepcopy(data['children']);pk,ck=data['parent_key'],data['child_key'];requested=set(data['delete_keys']);existing={p[pk] for p in parents};targets=requested&existing;restricted=set()
    if data['policy']=='restrict':restricted={c[ck] for c in children if c.get(ck) is not None and c.get(ck) in targets};targets-=restricted
    parents=[p for p in parents if p[pk] not in targets]
    if data['policy']=='cascade':children=[c for c in children if c.get(ck) is None or c.get(ck) not in targets]
    elif data['policy']=='set_null':
        for c in children:
            if c.get(ck) is not None and c.get(ck) in targets:c[ck]=None
    return {'parents':parents,'children':children,'restricted':sorted(restricted)}
