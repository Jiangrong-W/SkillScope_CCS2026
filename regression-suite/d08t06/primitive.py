def solve(data):
    rows=data['records'];out=[]
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            if all(rows[i].get(k)==rows[j].get(k) for k in data['determinants']) and any(rows[i].get(k)!=rows[j].get(k) for k in data['dependents']):out.append([i,j])
    return {'violating_pairs':out}
