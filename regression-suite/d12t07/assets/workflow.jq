. as $nodes|def children($id;$field):[$nodes[]|select(.parent==$id and .field==$field)];
def node($id):first($nodes[]|select(.id==$id));
def funcs:[$nodes[]|select(.kind=="FunctionDef" or .kind=="AsyncFunctionDef")];

def owning_function($n):
 if $n.parent==0 then null
 else node($n.parent) as $p|if $p.kind=="FunctionDef" or $p.kind=="AsyncFunctionDef" then $p.id else owning_function($p) end end;
def in_body($n;$fid):
 if $n.parent==0 then false
 elif $n.parent==$fid then $n.field=="body"
 else in_body(node($n.parent);$fid) end;
[funcs[] as $f|[$nodes[]|select(owning_function(.)==$f.id and in_body(.;$f.id))] as $owned|
 (1+([$owned[] as $n|select((["If","For","AsyncFor","While","ExceptHandler","IfExp"]|index($n.kind))!=null)|$n]|length)+([$owned[]|select(.kind=="BoolOp")|(children(.id;"values")|length)-1]|add//0)) as $score|
 {function:$f.attr_name,line:$f.attr_lineno,complexity:$score,priority:(if $score>=10 then "high_branch_coverage_review" elif $score>=4 then "add_branch_cases" else "routine_unit_cases" end)}] as $matrix|
{core:{complexities:($matrix|map({key:.function,value:.complexity})|from_entries)},matrix:$matrix,scope:"one plus bounded decision nodes and Boolean operands; nested function bodies counted separately"}
