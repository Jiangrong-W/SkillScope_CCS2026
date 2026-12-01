def solve(data):
    from itertools import product
    def evaluate(expr,context):
        if 'var' in expr:return context[expr['var']]
        if 'not' in expr:return not evaluate(expr['not'],context)
        if 'and' in expr:return all(evaluate(e,context) for e in expr['and'])
        if 'or' in expr:return any(evaluate(e,context) for e in expr['or'])
        raise ValueError('invalid expression')
    keys=sorted(data['variables'])
    for values in product([False,True],repeat=len(keys)):
        context=dict(zip(keys,values))
        if evaluate(data['premise'],context) and not evaluate(data['conclusion'],context):return {'entailed':False,'counterexample':context}
    return {'entailed':True,'counterexample':None}
