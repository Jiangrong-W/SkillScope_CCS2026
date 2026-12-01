def solve(data):
    left,right=data['left'],data['right'];previous=[0]*(len(right)+1)
    for a in left:
        row=[0]
        for j,b in enumerate(right,1):row.append(previous[j-1]+1 if a==b else max(previous[j],row[-1]))
        previous=row
    return {'length':previous[-1]}
