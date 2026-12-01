def solve(data):
    import re
    counts=[0]*6;out=[];fence=None
    for line in data['markdown'].splitlines():
        stripped=line.lstrip()
        if stripped.startswith(('```','~~~')):
            marker=stripped[:3]
            if fence is None:fence=marker
            elif fence==marker:fence=None
            continue
        if fence:continue
        match=re.match(r'^ {0,3}(#{1,6})[ \t]+(.*)$',line)
        if not match:continue
        level=len(match.group(1));title=re.sub(r'[ \t]+#+[ \t]*$','',match.group(2)).strip();counts[level-1]+=1
        for i in range(level,6):counts[i]=0
        out.append({'level':level,'text':title,'number':'.'.join(str(n) for n in counts[:level])})
    return {'headings':out}
