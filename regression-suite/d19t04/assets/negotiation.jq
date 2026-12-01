def offer:
  if type!="array" or any(.[]; (.version|type)!="number" or .version!=(.version|floor) or (.capabilities|type)!="array" or any(.capabilities[];type!="string")) then error("invalid version offer") else . end
  | if (map(.version)|unique|length)!=length then error("duplicate version") else . end;
($client[0]|offer) as $c | ($server[0]|offer) as $s | $requirements[0].required_capabilities as $required
| if ($required|type)!="array" or any($required[];type!="string") then error("invalid required capability list") else . end
| [$c[] as $cv | $s[] | select(.version==$cv.version)
   | {version:.version,shared:([.capabilities[] as $cap|select($cv.capabilities|index($cap))|$cap]|unique)}
   | . + {missing:($required - .shared)}] | sort_by(-.version) as $candidates
| ($candidates|map(select(.missing|length==0))|first) as $selected
| {decision:(if $selected==null then {compatible:false,version:null,capabilities:[]} else {compatible:true,version:$selected.version,capabilities:$selected.shared} end),
   candidates:$candidates,required:$required,disposition:(if $selected==null then "blocked: no common version with required capabilities" else "compatible proposal; no connection opened" end)}
