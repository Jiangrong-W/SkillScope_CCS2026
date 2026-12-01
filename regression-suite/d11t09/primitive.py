def solve(data):
    result=[];errors=[]
    for i,item in enumerate(data['todo']):
        action=item['action'];cid=item['commit']
        if cid not in data['messages'] or action not in ('pick','squash','drop') or (action=='squash' and not result):errors.append(i);continue
        if action=='pick':result.append({'ids':[cid],'message':data['messages'][cid]})
        elif action=='squash':result[-1]['ids'].append(cid);result[-1]['message']+='\n\n'+data['messages'][cid]
    return {'commits':result,'errors':errors}
