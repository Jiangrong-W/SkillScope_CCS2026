def solve(data):
    import re
    sql=data['sql'];i=0;required=set()
    while i<len(sql):
        if sql.startswith('--',i):
            end=sql.find('\n',i+2);i=len(sql) if end<0 else end+1;continue
        if sql.startswith('/*',i):
            end=sql.find('*/',i+2);i=len(sql) if end<0 else end+2;continue
        if sql[i] in ("'",'"'):
            quote=sql[i];i+=1
            while i<len(sql):
                if sql[i]==quote:
                    if i+1<len(sql) and sql[i+1]==quote:i+=2;continue
                    i+=1;break
                i+=1
            continue
        if sql[i]==':' and (i==0 or sql[i-1]!=':') and not sql.startswith('::',i):
            match=re.match(r'[A-Za-z_][A-Za-z0-9_]*',sql[i+1:])
            if match:required.add(match.group());i+=len(match.group())+1;continue
        i+=1
    supplied=set(data['parameters']);return {'required':sorted(required),'missing':sorted(required-supplied),'unused':sorted(supplied-required)}
