def solve(data):
    commits=data['commits'];good=set(data['good']);bad=set(data['bad']);skip=set(data['skip'])
    lo=max((i for i,c in enumerate(commits) if c in good),default=-1)
    hi=min((i for i,c in enumerate(commits) if c in bad),default=len(commits))
    candidates=[i for i in range(lo+1,hi) if commits[i] not in skip and commits[i] not in good and commits[i] not in bad]
    pick=min(candidates,key=lambda i:(abs(2*i-lo-hi),i)) if candidates else None
    return {'next':commits[pick] if pick is not None else None,'interval':[lo,hi],'resolved':hi-lo==1}
