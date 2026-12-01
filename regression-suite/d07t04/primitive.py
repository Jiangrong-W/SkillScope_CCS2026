def solve(data):
    base=data['base'];override=data['override'];effective=dict(base);effective.update(override)
    changed=sorted(k for k in override if k not in base or override[k]!=base[k])
    return {'effective':effective,'changed_keys':changed,'violations':{'forbidden_overrides':sorted(set(override)&set(data['forbidden'])),'missing_required':sorted(k for k in data['required'] if k not in effective)}}
