($samples|split("\n")|map(gsub("\r$";"")|select(length>0))) as $lines
| if $lines[0]!="index,amplitude" then error("expected index,amplitude CSV header") else . end
| ($lines[1:]|map(split(","))) as $rows
| if any(range(0;($rows|length)); . as $i | ($rows[$i]|length)!=2 or ($rows[$i][0]|tonumber)!=$i) then error("noncontiguous sample index or malformed CSV row") else . end
| ($rows|map(.[1]|tonumber)) as $x
| ($x|length) as $n | $policy[0] as $p
| if $n<2 or $p.sample_rate<=0 or $p.minimum_lag<1 or $p.maximum_lag>=$n or $p.maximum_lag<$p.minimum_lag then error("invalid sample/lag policy") else . end
| (($x|add)/$n) as $mean | ($x|map(.-$mean)) as $centered
| ([$centered[]|.*.]|add) as $variance
| [range($p.minimum_lag;$p.maximum_lag+1)|. as $lag|{lag:$lag,correlation:(if $variance==0 then 0 else ([range(0;$n-$lag)|. as $i|$centered[$i]*$centered[$i+$lag]]|add)/$variance end)}] as $scans
| ($scans|sort_by(-.correlation,.lag)|first) as $best
| {answer:{lag:(if $variance==0 then null else $best.lag end),frequency:(if $variance==0 then null else $p.sample_rate/$best.lag end),correlations:($scans|map({key:(.lag|tostring),value:.correlation})|from_entries)},
    scans:$scans,variance_sum:$variance,mean:$mean,
    review:(if $variance==0 then "constant signal: no period estimate" elif $best.correlation<=0 then "weak/negative peak: machine maximum is not strong periodic evidence" else "positive candidate peak; inspect longer capture and competing lags" end)}
