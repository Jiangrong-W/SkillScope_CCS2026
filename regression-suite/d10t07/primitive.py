def solve(data):
    import re
    text=data['bibtex'].strip();m=re.match(r'@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,',text);result={'type':None,'key':None,'fields':{},'valid':False}
    if not m:return result
    result.update(type=m.group(1).lower(),key=m.group(2));i=m.end()
    def skip():
        nonlocal i
        while i<len(text) and (text[i].isspace() or text[i]==','):i+=1
    while True:
        skip()
        if i>=len(text):return result
        if text[i]=='}':result['valid']=not text[i+1:].strip();return result
        field=re.match(r'([A-Za-z][A-Za-z0-9_]*)\s*=\s*',text[i:])
        if not field:return result
        name=field.group(1).lower();i+=field.end()
        if i>=len(text) or text[i] not in ('{','"'):return result
        opening=text[i];i+=1;start=i;depth=1;escaped=False
        while i<len(text):
            ch=text[i]
            if escaped:escaped=False;i+=1;continue
            if ch=='\\':escaped=True;i+=1;continue
            if opening=='{' and ch=='{':depth+=1
            elif (opening=='{' and ch=='}') or (opening=='"' and ch=='"'):
                depth-=1
                if depth==0:break
            i+=1
        if depth:return result
        result['fields'][name]=text[start:i];i+=1
