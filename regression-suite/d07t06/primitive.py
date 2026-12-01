def solve(data):
    import re
    from decimal import Decimal
    units={'duration':{'ms':1,'s':1000,'m':60000,'h':3600000},'bytes':{'B':1,'KiB':1024,'MiB':1048576}};out=[]
    for item in data['values']:
        kind=item['kind'];text=item['value'];m=re.fullmatch(r'\s*([+-]?\d+(?:\.\d+)?)\s*([A-Za-z]+)\s*',text)
        if not m or m.group(2) not in units.get(kind,{}):out.append({'error':'invalid_unit','input':text});continue
        value=Decimal(m.group(1))*units[kind][m.group(2)]
        if value!=value.to_integral_value():out.append({'error':'fractional_canonical_unit','input':text})
        else:out.append({'kind':kind,'value':int(value)})
    return out
