def solve(data):
    mapped=[]
    hunks=sorted(data['hunks'],key=lambda h:h['old_start'])
    for position in data['positions']:
        shift=0;result=position
        for h in hunks:
            start=h['old_start'];old=h['old_count'];new=h['new_count']
            if old and start<=position<start+old:result=None;break
            if position>=start+old:shift+=new-old
        mapped.append(None if result is None else position+shift)
    return {'mapped':mapped}
