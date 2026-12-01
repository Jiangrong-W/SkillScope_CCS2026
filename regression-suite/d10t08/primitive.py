def solve(data):
    import xml.etree.ElementTree as ET
    w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}';root=ET.fromstring(data['xml']);out=[]
    for p in root.iter(w+'p'):
        style=p.find(w+'pPr/'+w+'pStyle');text=''.join(t.text or '' for t in p.iter(w+'t'));out.append({'text':text,'style':style.get(w+'val') if style is not None else None})
    return {'paragraphs':out}
