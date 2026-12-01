def solve(data):
    import ast,re
    result=[]
    for fn in ast.parse(data['source']).body:
        if not isinstance(fn,(ast.FunctionDef,ast.AsyncFunctionDef)):continue
        args=[a.arg for a in fn.args.posonlyargs+fn.args.args+fn.args.kwonlyargs]
        if fn.args.vararg:args.append(fn.args.vararg.arg)
        if fn.args.kwarg:args.append(fn.args.kwarg.arg)
        documented=re.findall(r'(?m)^\s*:param\s+(\w+)\s*:',ast.get_docstring(fn) or '')
        result.append({'name':fn.name,'missing':sorted(set(args)-set(documented)),'unknown':sorted(set(documented)-set(args))})
    return {'functions':result}
