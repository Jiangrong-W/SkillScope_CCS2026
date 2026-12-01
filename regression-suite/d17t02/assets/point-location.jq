def magnitude:if .<0 then -. else . end;
def locate($p;$poly):
 reduce range(0;($poly|length)) as $i ({inside:false,boundary:false};
  $poly[$i] as $a | $poly[($i+1)%($poly|length)] as $b
  | if (((($b[0]-$a[0])*($p[1]-$a[1])-($b[1]-$a[1])*($p[0]-$a[0]))|magnitude)<1e-12)
       and $p[0]>=([$a[0],$b[0]]|min) and $p[0]<=([$a[0],$b[0]]|max)
       and $p[1]>=([$a[1],$b[1]]|min) and $p[1]<=([$a[1],$b[1]]|max) then .boundary=true else . end
  | if (($a[1]>$p[1])!=($b[1]>$p[1])) then
      if $p[0] < $a[0]+($p[1]-$a[1])*($b[0]-$a[0])/($b[1]-$a[1]) then .inside=(.inside|not) else . end else . end)
 | if .boundary then "boundary" elif .inside then "inside" else "outside" end;
$boundary[0].geometry.coordinates[0] as $ring
| (if ($ring|length)>1 and $ring[0]==$ring[-1] then $ring[:-1] else $ring end) as $poly
| if ($poly|length)<3 then error("Polygon needs at least three vertices") else {classifications:[.[]|locate(.;$poly)]} end
