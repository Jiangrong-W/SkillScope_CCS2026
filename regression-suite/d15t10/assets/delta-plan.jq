def decode($b;$i;$points):
  if $i>=($b|length) then $points|implode
  else $b[$i] as $v
  | (if $v<128 then 1 elif $v>=194 and $v<=223 then 2 elif $v>=224 and $v<=239 then 3 elif $v>=240 and $v<=244 then 4 else error("invalid UTF8") end) as $n
  | if $i+$n>($b|length) or any(range(1;$n); $b[$i+.]<128 or $b[$i+.]>191) then error("invalid UTF8")
    else (if $n==1 then $v elif $n==2 then ($v-192)*64+$b[$i+1]-128 elif $n==3 then ($v-224)*4096+($b[$i+1]-128)*64+$b[$i+2]-128 else ($v-240)*262144+($b[$i+1]-128)*4096+($b[$i+2]-128)*64+$b[$i+3]-128 end) as $cp
    | if ($n==2 and $cp<128) or ($n==3 and $cp<2048) or ($n==4 and $cp<65536) or ($cp>=55296 and $cp<=57343) or $cp>1114111 then error("invalid UTF8") else decode($b;$i+$n;$points+[$cp]) end end end;
def text($b):decode($b;0;[]);
def scan($new;$blocks;$n;$i;$literal;$ops;$reused):
  if $i+$n>($new|length) then ($literal+$new[$i:]) as $tail | {operations:($ops+(if ($tail|length)>0 then [{literal:text($tail)}] else [] end)),reused_bytes:$reused}
  else ([$blocks[]|select(.bytes==$new[$i:$i+$n])][0]) as $match
  | if $match!=null then scan($new;$blocks;$n;$i+$n;[];$ops+(if ($literal|length)>0 then [{literal:text($literal)}] else [] end)+[{copy:$match.offset,length:$n}];$reused+$n)
    else scan($new;$blocks;$n;$i+1;$literal+[$new[$i]];$ops;$reused) end end;
($size|tonumber) as $n | if $n<1 or $n!=($n|floor) then error("positive byte block size required") else
 [range(0;($old|length)-$n+1;$n) as $offset | $old[$offset:$offset+$n] as $bytes | select((try text($bytes) catch null)!=null) | {offset:$offset,bytes:$bytes}] as $blocks
 | scan($new;$blocks;$n;0;[];[];0) end
