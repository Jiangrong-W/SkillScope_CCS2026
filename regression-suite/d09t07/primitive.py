def solve(data):
    text=data['text'];n=len(text)
    if not n:return {'unit':'','repetitions':0}
    for k in range(1,n+1):
        if n%k==0 and text[:k]*(n//k)==text:return {'unit':text[:k],'repetitions':n//k}
