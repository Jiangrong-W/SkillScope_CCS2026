def solve(data):
    import ast,copy
    groups={}
    for fn in ast.parse(data['source']).body:
        if not isinstance(fn,(ast.FunctionDef,ast.AsyncFunctionDef)):continue
        bound={a.arg for a in fn.args.posonlyargs+fn.args.args+fn.args.kwonlyargs}
        if fn.args.vararg:bound.add(fn.args.vararg.arg)
        if fn.args.kwarg:bound.add(fn.args.kwarg.arg)
        for n in ast.walk(fn):
            if isinstance(n,ast.Name) and isinstance(n.ctx,(ast.Store,ast.Del)):bound.add(n.id)
        mapping={}
        def rename(name):
            if name not in mapping:mapping[name]='v'+str(len(mapping))
            return mapping[name]
        class Normalize(ast.NodeTransformer):
            def visit_arg(self,n):
                n.arg=rename(n.arg);return self.generic_visit(n)
            def visit_Name(self,n):
                if n.id in bound:n.id=rename(n.id)
                return n
        clone=copy.deepcopy(fn);clone.name='function';Normalize().visit(clone)
        key=ast.dump(clone,include_attributes=False)
        groups.setdefault(key,[]).append(fn.name)
    return {'duplicate_groups':sorted([names for names in groups.values() if len(names)>1],key=lambda x:x[0])}
