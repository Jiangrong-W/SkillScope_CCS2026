def run($left;$right):
 if (.free|length)==0 then . else .free[0] as $p | .free=.free[1:]
 | ($left[$p][.next[$p]]) as $r | .next[$p]+=1 | .matches[$r] as $old
 | ($old==null or (($right[$r]|index($p))<($right[$r]|index($old)))) as $accept
 | .history+=[{apprentice:$p,mentor:$r,decision:(if $accept then "ACCEPT" else "REJECT" end),displaced:(if $accept then $old else null end)}]
 | if $accept then .matches[$r]=$p | if $old!=null then .free+=[$old] else . end else .free+=[$p] end
 | run($left;$right) end;
. as $people | ([$people[].name]|sort) as $ln | ([$mentors[].name]|sort) as $rn
| if ($ln|length)!=($rn|length) or ($ln|length)>100 or ($ln|unique|length)!=($ln|length) or ($rn|unique|length)!=($rn|length) or any($people[];(.name|type)!="string" or (.preferences|sort)!=$rn or (.preferences|unique|length)!=($rn|length)) or any($mentors[];(.name|type)!="string" or (.preferences|sort)!=$ln or (.preferences|unique|length)!=($ln|length)) then error("Complete strict reciprocal rankings required") else . end
| ($people|map({key:.name,value:.preferences})|from_entries) as $left | ($mentors|map({key:.name,value:.preferences})|from_entries) as $right
| {free:$ln,next:($ln|map({key:.,value:0})|from_entries),matches:{},history:[]}|run($left;$right) as $state
| ([$state.matches|to_entries[]|[.value,.key]]|sort) as $pairs
| ($pairs|map({key:.[0],value:.[1]})|from_entries) as $partner
| [$ln[] as $p|$rn[] as $r|select($partner[$p]!=$r and (($left[$p]|index($r))<($left[$p]|index($partner[$p]))) and (($right[$r]|index($p))<($right[$r]|index($state.matches[$r]))))|[$p,$r]] as $blocking
| if ($blocking|length)>0 then error("Pairing failed blocking-pair audit") else {core:{matching_pairs:$pairs},history:$state.history,blocking_pairs:$blocking} end
