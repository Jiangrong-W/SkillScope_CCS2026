def solve(data):
    left,right=data['left'],data['right'];row=list(range(len(right)+1))
    for i,a in enumerate(left,1):
        new=[i]
        for j,b in enumerate(right,1):new.append(min(row[j]+1,new[j-1]+1,row[j-1]+(a!=b)))
        row=new
    return {'distance':row[-1]}
