if type != "array" or length == 0 or .[0].kind != "Module" then error("A parsed source Module is required; an absent AST is not a clean review") else . end |
. as $nodes|def children($id;$field):[$nodes[]|select(.parent==$id and .field==$field)];
def node($id):first($nodes[]|select(.id==$id));
def funcs:[$nodes[]|select(.kind=="FunctionDef" or .kind=="AsyncFunctionDef")];

def mutable($value):
 if (["List","Dict","Set"]|index($value.kind))!=null then true
 elif $value.kind=="Call" then (children($value.id;"func")|first) as $fn|$fn.kind=="Name" and (["list","dict","set"]|index($fn.attr_id))!=null
 else false end;
[funcs[] as $f|(children($f.id;"args")|first) as $args|
 (children($args.id;"posonlyargs")+children($args.id;"args")) as $pos|children($args.id;"defaults") as $defaults|children($args.id;"kwonlyargs") as $kw|children($args.id;"kw_defaults") as $kwdefaults|
 ([range(0;($defaults|length)) as $i|{arg:$pos[($pos|length)-($defaults|length)+$i],value:$defaults[$i]}]+[range(0;($kwdefaults|length)) as $i|{arg:$kw[$i],value:$kwdefaults[$i]}])[]|
 select(mutable(.value))|{function:$f.attr_name,parameter:.arg.attr_arg,line:.value.attr_lineno}]|sort_by(.line,.function,.parameter) as $findings|
{core:{findings:$findings},queue:[$findings[]|. + {correction:"Use None sentinel, then allocate a fresh collection inside the function; review callers and preserve intended shared state explicitly.",auto_rewrite:false}],gate:{ready:(($findings|length)==0),review_count:($findings|length),source_executed:false}}
