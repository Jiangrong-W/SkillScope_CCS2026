def solve(data):
    import textwrap
    lines=[]
    for p in data['paragraphs']:lines.extend(textwrap.wrap(p,width=data['width'],break_long_words=True,break_on_hyphens=False) or [''])
    n=data['page_lines'];return {'pages':[lines[i:i+n] for i in range(0,len(lines),n)],'line_count':len(lines)}
