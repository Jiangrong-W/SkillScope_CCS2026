def solve(data):
    import ast
    found=set()
    def visit(node):
        for _,value in ast.iter_fields(node):
            if isinstance(value,list):
                terminal=False
                for child in value:
                    if not isinstance(child,ast.AST):continue
                    if isinstance(child,ast.stmt):
                        if terminal:found.add(child.lineno)
                        if isinstance(child,(ast.Return,ast.Raise,ast.Break,ast.Continue)):terminal=True
                    visit(child)
            elif isinstance(value,ast.AST):visit(value)
    visit(ast.parse(data['source']))
    return {'unreachable_lines':sorted(found)}
