def solve(data):
    files=dict(data['files']);errors=[]
    for i,c in enumerate(data['changes']):
        op=c['op'];p=c['path'];d=c.get('destination')
        if op=='add' and p not in files:files[p]=c['content']
        elif op=='modify' and p in files:files[p]=c['content']
        elif op=='delete' and p in files:del files[p]
        elif op=='rename' and p in files and d not in files:files[d]=files.pop(p)
        else:errors.append(i)
    return {'files':files,'errors':errors}
