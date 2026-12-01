def root($parents;$n):if $parents[$n|tostring]==$n then $n else root($parents;$parents[$n|tostring]) end;
. as $s|if (.nodes|unique|length)!=(.nodes|length) or any(.edges[]; . as $e|($s.nodes|index($e[0]))==null or ($s.nodes|index($e[1]))==null or ($e[2]|type)!="number") then error("registered unique nodes and numeric edge costs required") else . end|
[.edges[]|. as [$a,$b,$w]|([$a,$b]|sort) as $ends|[$ends[0],$ends[1],$w]]|sort_by(.[2],.[0],.[1]) as $edges|
reduce $edges[] as $e ({parents:($s.nodes|map({key:(.|tostring),value:.})|from_entries),selected:[],total:0};
 root(.parents;$e[0]) as $a|root(.parents;$e[1]) as $b|if $a!=$b then .parents[$a|tostring]=$b|.selected+=[$e]|.total+=$e[2] else . end)|.parents as $parents|
([$s.nodes[]|{node:.,root:root($parents;.)}]|group_by(.root)|map(map(.node)|sort)) as $components|
{core:{total_weight:.total,edges:.selected},components:$components,gate:{fully_connected:(($components|length)<=1),component_count:($components|length),total_cost:.total,decision:(if ($components|length)>1 then "hold disconnected components for separate links or separate projects" else "review connected minimum-cost proposal" end),installed:false},nodes:$s.nodes}
