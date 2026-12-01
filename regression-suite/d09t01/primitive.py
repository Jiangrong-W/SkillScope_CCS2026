def solve(data):
    text=data['text'];stack=[];quote=None;quote_start=None;escaped=False;pairs={')':'(',']':'[','}':'{'}
    for i,ch in enumerate(text):
        if quote is not None:
            if escaped:escaped=False
            elif ch=='\\':escaped=True
            elif ch==quote:quote=None
            continue
        if ch in ("'",'"'):quote=ch;quote_start=i
        elif ch in '([{':stack.append((ch,i))
        elif ch in pairs:
            if not stack or stack[-1][0]!=pairs[ch]:return {'valid':False,'error_index':i,'unclosed':[p for c,p in stack]}
            stack.pop()
    return {'valid':not stack and quote is None,'error_index':quote_start if quote is not None else None,'unclosed':[p for c,p in stack]}
