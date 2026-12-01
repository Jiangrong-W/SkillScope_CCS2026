def solve(data):
    import copy,math
    records=copy.deepcopy(data['records']);errors=[]
    for i,r in enumerate(records):
        for field,kind in sorted(data['types'].items()):
            if field not in r or r[field] is None:continue
            value=r[field]
            try:
                if kind=='string':new=str(value)
                elif kind=='int':
                    if isinstance(value,bool) or isinstance(value,float) and (not math.isfinite(value) or not value.is_integer()):raise ValueError()
                    new=int(value)
                elif kind=='float':
                    new=float(value)
                    if not math.isfinite(new):raise ValueError()
                elif kind=='bool':
                    if isinstance(value,bool):new=value
                    elif str(value).strip().lower() in ('true','1'):new=True
                    elif str(value).strip().lower() in ('false','0'):new=False
                    else:raise ValueError()
                else:raise ValueError()
                r[field]=new
            except (ValueError,TypeError,OverflowError):errors.append({'row':i,'field':field})
    return {'records':records,'errors':errors}
