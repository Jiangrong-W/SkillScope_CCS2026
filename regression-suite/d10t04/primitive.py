def solve(data):
    lines=[line.strip() for line in data['table'].strip().splitlines() if line.strip()]
    def cells(line):return [c.strip() for c in line.strip('|').split('|')]
    rows=[cells(l) for l in lines];header=rows[0];markers=rows[1];body=rows[2:];n=len(header);widths=[max(3,max(len(r[i]) for r in [header]+body)) for i in range(n)];align=[]
    for m in markers:align.append('center' if m.startswith(':') and m.endswith(':') else 'right' if m.endswith(':') else 'left')
    def render(row):
        values=[]
        for i,cell in enumerate(row):values.append(cell.center(widths[i]) if align[i]=='center' else cell.rjust(widths[i]) if align[i]=='right' else cell.ljust(widths[i]))
        return '| '+' | '.join(values)+' |'
    separators=[]
    for i,m in enumerate(markers):
        w=widths[i];separators.append(':'+('-'*(w-2))+':' if align[i]=='center' else ('-'*(w-1))+':' if align[i]=='right' else ':'+('-'*(w-1)) if m.startswith(':') else '-'*w)
    output=[render(header),'| '+' | '.join(separators)+' |']+[render(r) for r in body]
    return {'table':'\n'.join(output),'widths':widths}
