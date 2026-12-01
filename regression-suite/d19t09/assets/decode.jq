def nibble: ascii_downcase|explode[0] | if .>=48 and .<=57 then .-48 elif .>=97 and .<=102 then .-87 else error("invalid hex digit") end;
def unhex:
  . as $s | if (length%2)!=0 then error("odd byte hex length") else [range(0;length;2)|. as $i|(($s[$i:$i+1]|nibble)*16+($s[$i+1:$i+2]|nibble))] end;
def parsebytes($b;$i):
  if $i>=($b|length) then {points:[],pending:[],error:null}
  else $b[$i] as $a |
    (if $a<128 then 1 elif $a>=194 and $a<=223 then 2 elif $a>=224 and $a<=239 then 3 elif $a>=240 and $a<=244 then 4 else 0 end) as $n |
    if $n==0 then {points:[],pending:[],error:$i}
    else [$b[$i+1:([($i+$n),($b|length)]|min)][] | .>=128 and .<=191] as $valid |
      (all($valid[];.) and (if ($b|length)>$i+1 then
         if $a==224 then $b[$i+1]>=160 elif $a==237 then ($b[$i+1]<=159 or ($b|length)<$i+$n) elif $a==240 then $b[$i+1]>=144 elif $a==244 then $b[$i+1]<=143 else true end
         else true end)) as $ok |
      if $ok|not then {points:[],pending:[],error:$i}
      elif $i+$n>($b|length) then {points:[],pending:$b[$i:],error:null}
      else (if $n==1 then $a elif $n==2 then ($a-192)*64+$b[$i+1]-128 elif $n==3 then ($a-224)*4096+($b[$i+1]-128)*64+$b[$i+2]-128 else ($a-240)*262144+($b[$i+1]-128)*4096+($b[$i+2]-128)*64+$b[$i+3]-128 end) as $cp
        | parsebytes($b;$i+$n) | .points=([$cp]+.points)
      end
    end
  end;
def hexbytes: map(. as $v | "0123456789abcdef"[($v/16|floor):($v/16|floor)+1]+"0123456789abcdef"[($v%16):($v%16)+1])|join("");
($chunks | if endswith("\n") then split("\n")[:-1] else split("\n") end | map(unhex)) as $parts
| reduce $parts[] as $part ({points:[],pending:[],offset:0,error:null,trace:[]};
    if .error!=null then . else . as $old |
      parsebytes(.pending+$part;0) as $r |
      .points += $r.points |
      .pending=(if $r.error!=null then $old.pending else $r.pending end) |
      .error=(if $r.error!=null then $old.offset-($old.pending|length)+$r.error else null end) |
      .offset += ($part|length) |
      .trace += [{chunk_bytes:($part|length),total_bytes:.offset,pending_hex:(.pending|hexbytes),error_offset:.error}]
    end)
| if $policy[0].final and (.pending|length)>0 and .error==null then .error=.offset-(.pending|length) else . end
| {answer:{text:(.points|implode),pending_hex:(.pending|hexbytes),error_offset:.error},trace:.trace,
   disposition:(if .error!=null then "invalid UTF-8; keep capture for review" elif (.pending|length)>0 then "valid prefix; await more bytes" else "complete valid UTF-8" end)}
