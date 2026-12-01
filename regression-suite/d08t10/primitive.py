def solve(data):
    txs=data['transactions'];out=[]
    for t in sorted(txs,key=lambda x:x['id']):
        for other in sorted(txs,key=lambda x:x['id']):
            keys=sorted(set(t['writes'])&set(other['writes']))
            if t['id']!=other['id'] and t['start']<other['commit']<t['commit'] and keys:out.append({'transaction':t['id'],'against':other['id'],'keys':keys})
    return {'conflicts':out}
