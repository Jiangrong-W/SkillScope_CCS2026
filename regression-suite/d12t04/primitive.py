def solve(data):
    import ast
    calls=[]
    for n in ast.walk(ast.parse(data['source'])):
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in ('eval','exec'):
            arg=n.args[0] if n.args else None
            calls.append({'name':n.func.id,'line':n.lineno,'literal':isinstance(arg,ast.Constant) and isinstance(arg.value,str)})
    return {'calls':sorted(calls,key=lambda r:r['line'])}
