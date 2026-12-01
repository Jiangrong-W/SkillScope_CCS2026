def solve(data):
    import shlex
    try:return {'tokens':shlex.split(data['command'],posix=True),'valid':True}
    except ValueError:return {'tokens':[],'valid':False}
