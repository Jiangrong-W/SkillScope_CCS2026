. as $s|[.required[] as $r|select(($s.sections|index($r))==null)|$r] as $missing|
[.required[] as $r|select(([$s.sections[]|select(.==$r)]|length)>1)|$r] as $duplicates|
[.sections[] as $name|select(($s.required|index($name))!=null)|$s.required|index($name)] as $ranks|($ranks==($ranks|sort)) as $ordered|
{core:{valid:(($missing|length)==0 and ($duplicates|length)==0 and $ordered),missing:$missing,duplicates:$duplicates,order_valid:$ordered},checklist:[.required|to_entries[]|. as $r|{section:.value,required_rank:.key,present:($s.sections|index($r.value)!=null),occurrences:([$s.sections[]|select(.==$r.value)]|length)}],extra_sections:[.sections[] as $n|select(($s.required|index($n))==null)|$n]}
