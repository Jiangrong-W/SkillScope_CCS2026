($mask|split("\n")|map(split("#")[0])|join(" ")|[scan("\\S+")]) as $tokens
| if $tokens[0]!="P1" then error("ASCII P1 PBM required") else . end
| ($tokens[1]|tonumber) as $w | ($tokens[2]|tonumber) as $h | ($tokens[3:]|map(tonumber)) as $values
| $policy[0].kernel_size as $k
| if $w<1 or $h<1 or $w!=($w|floor) or $h!=($h|floor) or ($values|length)!=$w*$h or any($values[];.!=0 and .!=1) or $k<1 or $k%2!=1 or $k!=($k|floor) then error("invalid mask shape or odd kernel") else . end
| ($k/2|floor) as $r
| (reduce range(0;$h) as $y ({};
    reduce range(0;$w) as $x (. ; if $values[$y*$w+$x]==1 then
      reduce range(-$r;$r+1) as $dy (. ; reduce range(-$r;$r+1) as $dx (. ; .["\($y+$dy),\($x+$dx)"]=true)) else . end))) as $expanded
| [range(0;$h)|. as $y|[range(0;$w)|. as $x|if all(range(-$r;$r+1); . as $dy|all(range(-$r;$r+1);. as $dx|$expanded["\($y+$dy),\($x+$dx)"]==true)) then 1 else 0 end]] as $closed
| {answer:{closed_image:$closed},width:$w,height:$h,kernel:$k,
   changes:[range(0;$h)|. as $y|range(0;$w)|. as $x|select($values[$y*$w+$x]!=$closed[$y][$x])|{x:$x,y:$y,old:$values[$y*$w+$x],new:$closed[$y][$x]}]}
