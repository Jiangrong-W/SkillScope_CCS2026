def solve(data):
    import ast
    fields=[]
    def format_text(n):
        if n is None:return None
        result=''
        for v in n.values:
            if isinstance(v,ast.Constant):result+=str(v.value)
            elif isinstance(v,ast.FormattedValue):
                result+='{'+ast.unparse(v.value)+(('!'+chr(v.conversion)) if v.conversion!=-1 else '')+((':'+format_text(v.format_spec)) if v.format_spec else '')+'}'
        return result
    class Visit(ast.NodeVisitor):
        def visit_FormattedValue(self,n):
            fields.append({'expression':ast.unparse(n.value),'conversion':chr(n.conversion) if n.conversion!=-1 else None,'format':format_text(n.format_spec),'line':n.lineno})
            self.generic_visit(n)
    Visit().visit(ast.parse(data['source']))
    return {'fields':fields}
