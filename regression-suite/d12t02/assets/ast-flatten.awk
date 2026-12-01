function quoted(s,    t) {t=s;gsub(/\\/,"\\\\",t);gsub(/\"/,"\\\"",t);gsub(/\r/,"\\r",t);gsub(/\t/,"\\t",t);return "\"" t "\""}
{
 line=$0; match(line,/[^ ]/);indent=RSTART-1;sub(/^ */,"",line)
 for (depth in active) if (depth+0>=indent) delete active[depth]
 for (depth in listfield) if (depth+0>=indent) delete listfield[depth]
 parent=0; best=-1
 for (depth in active) if (depth+0<indent && depth+0>best) {best=depth+0;parent=active[depth]}
 field=""; bestlist=-1
 for (depth in listfield) if (depth+0<indent && depth+0>bestlist && depth+0>best) {bestlist=depth+0;field=listfield[depth]}
 if (line ~ /^[A-Za-z_][A-Za-z0-9_]*=\[/) {split(line,part,"=");listfield[indent]=part[1];next}
 candidate=line
 if (candidate ~ /^[A-Za-z_][A-Za-z0-9_]*=/) {split(candidate,part,"=");field=part[1];candidate=substr(candidate,length(field)+2)}
 if (candidate ~ /^[A-Za-z_][A-Za-z0-9_]*\(/) {
  split(candidate,part,"(");n++;kind[n]=part[1];parents[n]=parent;fields[n]=field;active[indent]=n;next
 }
 if (line ~ /^None[,\])]*/) {n++;kind[n]="__None";parents[n]=parent;fields[n]=field;next}
 if (line ~ /^(name|arg|id|lineno|end_lineno)=/) {
  split(line,part,"=");key=part[1];value=substr(line,length(key)+2);sub(/[,\])]+$/,"",value)
  if (key=="lineno" || key=="end_lineno") attrs[parent,key]=value+0
  else {sub(/^['\"]/,"",value);sub(/['\"]$/,"",value);attrs[parent,key]=value}
 }
}
END {
 printf "["
 for (i=1;i<=n;i++) {
  if(i>1)printf ","
  printf "{\"id\":%d,\"parent\":%d,\"kind\":%s,\"field\":%s",i,parents[i],quoted(kind[i]),quoted(fields[i])
  keys[1]="name";keys[2]="arg";keys[3]="id";keys[4]="lineno";keys[5]="end_lineno"
  for(j=1;j<=5;j++) {key=keys[j];if((i SUBSEP key) in attrs)printf ",%s:%s",quoted("attr_" key),((key=="lineno" || key=="end_lineno") ? attrs[i,key] : quoted(attrs[i,key]))}
  printf "}"
 }
 print "]"
}
