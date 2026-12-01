def applychanges($events):reduce $events[] as $e (.;if $e.op=="set" then .[$e.key]=$e.value else del(.[$e.key]) end);
. as $s|reduce (.log|to_entries[]) as $row ({db:$s.database,pending:{},seen:[],committed:[],audit:[]};
 $row.value as $e|.seen += [$e.transaction]|
 if $e.op=="set" or $e.op=="delete" then .pending[$e.transaction]=((.pending[$e.transaction]//[])+[$e])
 elif $e.op=="commit" then (.pending[$e.transaction]//[]) as $changes|.db |= applychanges($changes)|del(.pending[$e.transaction])|.committed += [$e.transaction]|.audit += [{event:$row.key,transaction:$e.transaction,status:"committed",changes:($changes|length)}]
 elif $e.op=="abort" then del(.pending[$e.transaction])|.audit += [{event:$row.key,transaction:$e.transaction,status:"aborted",changes:0}]
 elif $e.op=="begin" then .pending[$e.transaction]=(.pending[$e.transaction]//[])
 else error("unknown WAL operation") end)|
{core:{database:.db,committed_transactions:.committed,discarded_transactions:((.seen|unique)-(.committed|unique))},commit_audit:.audit,recovery_scope:"only commit events apply their pending changes, in log order; uncommitted and aborted transactions do not affect the snapshot"}
