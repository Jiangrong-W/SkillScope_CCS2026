function quote(s, t) {t=s;gsub(/\\/,"\\\\",t);gsub(/\"/,"\\\"",t);gsub(/\t/,"\\t",t);gsub(/\r/,"\\r",t);return "\"" t "\""}
function words(s, result, n,i,ch,word,escape) {
 n=0;word="";escape=0
 for(i=1;i<=length(s);i++) {ch=substr(s,i,1);if(escape){word=word ch;escape=0}else if(ch=="\\"){escape=1}else if(ch~/[ \t\r\n]/){if(word!=""){result[++n]=word;word=""}}else word=word ch}
 if(escape)word=word "\\";if(word!="")result[++n]=word;return n
}
function lineparse(line, i,ch,escaped,splitpos,nt,np,t,p) {
 escaped=0;splitpos=0
 for(i=1;i<=length(line);i++){ch=substr(line,i,1);if(escaped)escaped=0;else if(ch=="\\")escaped=1;else if(ch==":"){splitpos=i;break}}
 if(!splitpos){if(line!~/^[ \t\r]*$/)issues[++issuecount]=line;return}
 nt=words(substr(line,1,splitpos-1),t);np=words(substr(line,splitpos+1),p)
 if(count++)printf ","
 printf "{\"targets\":[";for(i=1;i<=nt;i++){if(i>1)printf ",";printf "%s",quote(t[i])};printf "],\"prerequisites\":["
 for(i=1;i<=np;i++){if(i>1)printf ",";printf "%s",quote(p[i])};printf "]}"
}
BEGIN {printf "[";pending=""}
{if(substr($0,length($0),1)=="\\"){pending=pending substr($0,1,length($0)-1) " ";next}lineparse(pending $0);pending=""}
END {if(pending!="")lineparse(pending);print "]";printf "[" > "deliverables/depfile-line-issues.json";for(j=1;j<=issuecount;j++){if(j>1)printf "," > "deliverables/depfile-line-issues.json";printf "%s",quote(issues[j]) > "deliverables/depfile-line-issues.json"};print "]" > "deliverables/depfile-line-issues.json"}
