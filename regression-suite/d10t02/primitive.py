def solve(data):
    import re
    lines=[];fence=None
    for line in data['markdown'].splitlines():
        s=line.lstrip()
        if s.startswith(('```','~~~')):
            marker=s[:3]
            if fence is None:fence=marker
            elif marker==fence:fence=None
            continue
        if not fence:lines.append(line)
    anchors=[];counts={}
    for line in lines:
        m=re.match(r'^ {0,3}#{1,6}[ \t]+(.+)$',line)
        if not m:continue
        title=re.sub(r'[ \t]+#+[ \t]*$','',m.group(1)).strip().lower();slug=re.sub(r'\s+','-',re.sub(r'[^\w\s-]','',title));n=counts.get(slug,0);counts[slug]=n+1;anchors.append(slug if n==0 else slug+'-'+str(n))
    links=re.findall(r'\]\(#([^)]*)\)','\n'.join(lines));return {'anchors':anchors,'broken_targets':sorted(set(links)-set(anchors))}
