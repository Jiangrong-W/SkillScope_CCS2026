def solve(data):
    import ast
    tree=ast.parse(data['source']);used={n.id for n in ast.walk(tree) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)};imports=[]
    for n in ast.walk(tree):
        if isinstance(n,(ast.Import,ast.ImportFrom)):
            for alias in n.names:
                if alias.name=='*':continue
                name=alias.asname or (alias.name.split('.')[0] if isinstance(n,ast.Import) else alias.name)
                if name not in used:imports.append({'name':name,'line':n.lineno})
    return {'unused':sorted(imports,key=lambda r:(r['line'],r['name']))}
