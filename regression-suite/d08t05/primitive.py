def solve(data):
    out=[]
    for i,q in enumerate(data['queries']):
        equal=set(q['equal'])
        for index in data['indexes']:
            used=[]
            for col in index['columns']:
                if col in equal:used.append(col)
                elif col==q.get('range'):used.append(col);break
                else:break
            out.append({'query':i,'index':index['name'],'usable_columns':used})
    return out
