def solve(data):
    errors=[]
    def visit(value,schema,path):
        expected=schema.get('type');ok=True
        if expected=='object':ok=isinstance(value,dict)
        elif expected=='array':ok=isinstance(value,list)
        elif expected=='string':ok=isinstance(value,str)
        elif expected=='boolean':ok=isinstance(value,bool)
        elif expected=='integer':ok=isinstance(value,int) and not isinstance(value,bool)
        elif expected=='number':ok=isinstance(value,(int,float)) and not isinstance(value,bool)
        elif expected=='null':ok=value is None
        if not ok:errors.append({'pointer':path,'rule':'type'});return
        if 'enum' in schema and value not in schema['enum']:errors.append({'pointer':path,'rule':'enum'})
        if isinstance(value,(int,float)) and not isinstance(value,bool):
            if 'minimum' in schema and value<schema['minimum']:errors.append({'pointer':path,'rule':'minimum'})
            if 'maximum' in schema and value>schema['maximum']:errors.append({'pointer':path,'rule':'maximum'})
        def child(k):return path+'/'+str(k).replace('~','~0').replace('/','~1')
        if isinstance(value,dict):
            props=schema.get('properties',{})
            for k in schema.get('required',[]):
                if k not in value:errors.append({'pointer':child(k),'rule':'required'})
            for k in sorted(value):
                if k in props:visit(value[k],props[k],child(k))
                elif schema.get('additionalProperties') is False:errors.append({'pointer':child(k),'rule':'additionalProperties'})
        if isinstance(value,list) and 'items' in schema:
            for i,v in enumerate(value):visit(v,schema['items'],child(i))
    visit(data['document'],data['schema'],'');return sorted(errors,key=lambda e:(e['pointer'],e['rule']))
