def solve(data):
    text=data['text'];offsets=[0]
    for ch in text:offsets.append(offsets[-1]+len(ch.encode('utf8')))
    return {'offsets':[offsets[p] if 0<=p<=len(text) else None for p in data['positions']],'byte_length':offsets[-1]}
