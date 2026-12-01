def solve(data):
    if not(len(data['base'])==len(data['left'])==len(data['right'])):raise ValueError('Unequal lengths')
    result=[];conflicts=[]
    for i,(base,left,right) in enumerate(zip(data['base'],data['left'],data['right'])):
        if left==right:result.append(left)
        elif left==base:result.append(right)
        elif right==base:result.append(left)
        else:result.append(base);conflicts.append(i)
    return {'lines':result,'conflicts':conflicts}
