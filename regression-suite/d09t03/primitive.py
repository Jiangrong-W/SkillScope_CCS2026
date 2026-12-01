def solve(data):
    import unicodedata
    clusters=[];join_next=False
    for ch in data['text']:
        mark=unicodedata.combining(ch)!=0 or 0xfe00<=ord(ch)<=0xfe0f
        if ch=='‍':
            if clusters:clusters[-1]+=ch
            else:clusters.append(ch)
            join_next=True
        elif (mark or join_next) and clusters:clusters[-1]+=ch;join_next=False
        else:clusters.append(ch);join_next=False
    return {'clusters':clusters,'count':len(clusters)}
