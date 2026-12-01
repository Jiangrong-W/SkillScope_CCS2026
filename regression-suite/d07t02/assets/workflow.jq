def validate:
 if type!="object" or length!=1 then error("one policy operator required")
 elif has("all") then .all|map(validate)|true
 elif has("any") then .any|map(validate)|true
 elif has("not") then .not|validate
 elif has("eq") then if (.eq|length)==2 then true else error("eq requires key,value") end
 elif has("in") then if (.in|length)==2 and (.in[1]|type)=="array" then true else error("in requires key,values") end
 else error("unsupported policy operator") end;
def evaluate($ctx):
 if has("all") then [.all[]|evaluate($ctx)]|all
 elif has("any") then [.any[]|evaluate($ctx)]|any
 elif has("not") then .not|evaluate($ctx)|not
 elif has("eq") then .eq as [$k,$v]|($ctx|has($k)) and ($ctx[$k]==$v)
 else .in as [$k,$values]|($ctx|has($k)) and ($values|index($ctx[$k])!=null) end;
. as $source|(.policy|validate) as $valid|[.contexts[] as $ctx|$source.policy|evaluate($ctx)] as $core|
{core:$core,matrix:[range(0;($core|length)) as $i|{request:$i,context:$source.contexts[$i],allow:$core[$i],review:(if $core[$i] then "approved_by_policy" else "denied_do_not_override" end)}],decision:{allowed:([$core[]|select(.)]|length),denied:([$core[]|select(.==false)]|length),policy:$source.policy}}
