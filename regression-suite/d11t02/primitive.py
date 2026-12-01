def solve(data):
    import re
    hunks=[];cur=None;valid=True
    lines=data['patch'].splitlines()
    for index,line in enumerate(lines):
        if line.startswith('@@'):
            m=re.fullmatch(r'@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@(?:.*)',line)
            if not m:valid=False;cur=None;continue
            cur={'old_count':int(m.group(1) or 1),'new_count':int(m.group(2) or 1),'observed_old':0,'observed_new':0};hunks.append(cur)
        elif line.startswith('diff --git '):
            cur=None
        elif (line.startswith('--- ') and index+1<len(lines) and lines[index+1].startswith('+++ ')
              and (cur is None or (cur['old_count']==cur['observed_old'] and cur['new_count']==cur['observed_new']))):
            # After a complete hunk this pair starts the next file. Within an
            # incomplete hunk these same prefixes can be ordinary +/- content.
            cur=None
        elif cur is not None and line.startswith('\\ No newline'):continue
        elif cur is not None:
            if line.startswith(' '):cur['observed_old']+=1;cur['observed_new']+=1
            elif line.startswith('-'):cur['observed_old']+=1
            elif line.startswith('+'):cur['observed_new']+=1
            else:valid=False
    valid=valid and all(h['old_count']==h['observed_old'] and h['new_count']==h['observed_new'] for h in hunks)
    return {'valid':valid,'hunks':hunks}
