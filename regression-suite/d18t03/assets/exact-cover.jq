def search($remaining;$bundles;$selected):
 if ($remaining|length)==0 then ($selected|sort)
 else [$bundles|to_entries[]|select((.value.covers|length)>0 and ((.value.covers-$remaining)|length)==0)] as $eligible
 | ($remaining|sort_by(. as $column|[([$eligible[]|select(.value.covers|index($column))]|length),tostring])|.[0]) as $column
 | [$eligible[]|select(.value.covers|index($column))|.key] as $choices
 | reduce $choices[] as $index (null; if .!=null then . else search($remaining-$bundles[$index].covers;$bundles;$selected+[$index]) end)
 end;
map(.covers|=unique) as $bundles | ($requirements|unique) as $required
| if ($required|length)>16 or ($bundles|length)>24 or any($required[];type!="string") or any($bundles[];(.bundle_id|type)!="string" or (.covers|type)!="array") or ([$bundles[].bundle_id]|unique|length)!=($bundles|length) then error("Invalid or oversized work-order catalog") else . end
| search($required;$bundles;[]) as $answer
| {core:{selected_subset_indices:$answer},requirements:$required,bundles:$bundles,selected:[$answer[]? as $i|$bundles[$i]+{source_index:$i}],audit:[$bundles|to_entries[]|. as $row|{source_index:.key,bundle_id:.value.bundle_id,status:(if (.value.covers|length)==0 then "EMPTY" elif ((.value.covers-$required)|length)>0 then "UNKNOWN REQUIREMENT" elif ($answer//[]|index($row.key))!=null then "SELECTED" else "NOT SELECTED" end)}]}
