def permutations($items):if ($items|length)==0 then [] else $items[] as $x|permutations($items-[$x]) as $rest|[$x]+$rest end;
def edgeset:map(sort|unique)|unique|sort;
. as $s|if (.n|type)!="number" or .n!=(.n|floor) or .n<0 or .n>8 or any((.edges_a+.edges_b)[];any(.[];type!="number" or .!=floor or . < 0 or . >= $s.n)) then error("at most eight integer registered node labels required") else . end|
(.edges_b|edgeset) as $target|
(first(permutations([range(0;.n)]) as $map|select(([$s.edges_a[]|[$map[.[0]],$map[.[1]]]]|edgeset)==$target)|$map)//null) as $mapping|
{core:{isomorphic:($mapping!=null),mapping:$mapping},mapping_register:(if $mapping==null then [] else [range(0;$s.n)|{old_node:.,new_node:$mapping[.]}] end),gate:{safe_renaming:($mapping!=null),node_count:$s.n,original_unique_edges:($s.edges_a|edgeset|length),replacement_unique_edges:($target|length),edge_preservation_verified:($mapping!=null),applied:false},old_edges:$s.edges_a,new_edges:$s.edges_b}
