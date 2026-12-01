def solve(data):
    import ast
    package=data['package'].split('.') if data['package'] else [];result=[]
    for n in ast.walk(ast.parse(data['source'])):
        if not isinstance(n,ast.ImportFrom):continue
        if n.level==0:module=n.module;valid=module is not None
        elif n.level>len(package):module=None;valid=False
        else:
            base=package[:len(package)-n.level+1];module='.'.join(base+([n.module] if n.module else []));valid=True
        result.append({'line':n.lineno,'module':module,'valid':valid})
    return {'imports':sorted(result,key=lambda x:x['line'])}
