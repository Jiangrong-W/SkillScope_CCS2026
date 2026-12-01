def solve(data):
    import ast
    functions=[]
    for n in ast.parse(data['source']).body:
        if not isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) or n.name.startswith('_'):continue
        parameters=[]
        groups=[(n.args.posonlyargs,'positional_only'),(n.args.args,'positional_or_keyword'),([n.args.vararg] if n.args.vararg else [],'var_positional'),(n.args.kwonlyargs,'keyword_only'),([n.args.kwarg] if n.args.kwarg else [],'var_keyword')]
        for args,kind in groups:
            for a in args:parameters.append({'name':a.arg,'kind':kind,'annotation':ast.unparse(a.annotation) if a.annotation else None})
        functions.append({'name':n.name,'parameters':parameters,'returns':ast.unparse(n.returns) if n.returns else None})
    return {'functions':functions}
