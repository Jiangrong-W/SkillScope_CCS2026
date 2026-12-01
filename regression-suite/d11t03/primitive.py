def solve(data):
    lines=list(data['lines']);pos=data['start']-1;cursor=pos;replacement=[]
    if pos<0 or pos>len(lines):return {'applied':False,'lines':lines}
    for row in data['hunk']:
        if not row or row[0] not in ' +-':return {'applied':False,'lines':lines}
        if row[0] in ' -':
            if cursor>=len(lines) or lines[cursor]!=row[1:]:return {'applied':False,'lines':lines}
            cursor+=1
        if row[0] in ' +':replacement.append(row[1:])
    return {'applied':True,'lines':lines[:pos]+replacement+lines[cursor:]}
