def expand($roles;$todo;$seen;$allow;$deny):
 if ($todo|length)==0 then {visited:($seen|unique|sort),allow:($allow|unique|sort),deny:($deny|unique|sort)}
 else $todo[0] as $name|
 if ($seen|index($name))!=null then expand($roles;$todo[1:];$seen;$allow;$deny)
 elif ($roles|has($name)|not) then error("unknown inherited role: "+$name)
 else $roles[$name] as $r|expand($roles;$todo[1:]+($r.inherit//[]);$seen+[$name];$allow+($r.allow//[]);$deny+($r.deny//[])) end end;
. as $s|[.users|to_entries|sort_by(.key)[]|. as $u|expand($s.roles;$u.value;[];[];[])|. + {user:$u.key,effective:(.allow-.deny),denied_grants:((.allow|length)-((.allow-.deny)|length))}] as $audit|
{core:($audit|map({key:.user,value:.effective})|from_entries),inheritance:$audit,review:{users:($audit|length),policy:"transitive inheritance, visited-role cycle prevention, explicit deny wins",live_roles_changed:false}}
