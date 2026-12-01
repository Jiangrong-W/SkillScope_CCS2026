def solve(data):
    import ipaddress
    rules=[(ipaddress.ip_network(r['cidr'],strict=False),r['action']) for r in data['rules']];out=[]
    for address in data['addresses']:
        ip=ipaddress.ip_address(address);decision=data['default'];index=None
        for i,(network,action) in enumerate(rules):
            if ip.version==network.version and ip in network:decision=action;index=i;break
        out.append({'address':address,'decision':decision,'rule_index':index})
    return out
