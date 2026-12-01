def step($op):
 if .failed!=null then .
 elif $op.value.op=="set" then .working[$op.value.key]=$op.value.value|.audit += [{index:$op.key,op:"set",key:$op.value.key,status:"staged"}]
 elif $op.value.op=="delete" then del(.working[$op.value.key])|.audit += [{index:$op.key,op:"delete",key:$op.value.key,status:"staged"}]
 elif $op.value.op=="assert" then
 if (.working|has($op.value.key)) and .working[$op.value.key]==$op.value.value then .audit += [{index:$op.key,op:"assert",key:$op.value.key,status:"passed"}]
 else .failed=$op.key|.audit += [{index:$op.key,op:"assert",key:$op.value.key,status:"failed_rollback"}] end
 else error("unknown transaction operation") end;
. as $s|reduce (.operations|to_entries[]) as $op ({working:$s.database,failed:null,audit:[]};step($op))|
{core:{committed:(.failed==null),database:(if .failed==null then .working else $s.database end),failed_operation:.failed},operation_audit:.audit,decision:(if .failed==null then "committed isolated staged state" else "assert failed; original database restored, later operations skipped" end)}
