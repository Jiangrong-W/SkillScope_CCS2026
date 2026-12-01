def solve(data):
    closure=set(data['start'])
    while True:
        previous=set(closure)
        for dependency in data['dependencies']:
            if set(dependency['left'])<=closure:closure.update(dependency['right'])
        if closure==previous:break
    return {'closure':sorted(closure),'is_superkey':set(data['attributes'])<=closure}
