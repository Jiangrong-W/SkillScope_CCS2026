def absolute: startswith("/") or test("^[A-Za-z]:");
def walk($pending;$current;$active;$links):
  if ($pending|length)==0 then {resolved:(if ($current|length)==0 then "." else ($current|join("/")) end),status:"resolved"}
  else $pending[0] as $part | $pending[1:] as $tail
    | if ($part|type)=="object" then walk($tail;$current;($active-[$part.end]);$links)
      elif $part=="" or $part=="." then walk($tail;$current;$active;$links)
      elif $part==".." then if ($current|length)==0 then {resolved:null,status:"escape"} else walk($tail;$current[0:-1];$active;$links) end
      else ($current+[$part]|join("/")) as $candidate
        | if $links|has($candidate) then
            if $active|index($candidate) then {resolved:null,status:"cycle"}
            elif ($links[$candidate]|absolute) then {resolved:null,status:"escape"}
            else walk(($links[$candidate]|split("/"))+[{end:$candidate}]+$tail;$current;$active+[$candidate];$links) end
          else walk($tail;$current+[$part];$active;$links) end
      end
  end;
.links as $links | {results:[.paths[] | . as $path |
  (if absolute then {resolved:null,status:"escape"} else walk(split("/");[];[];$links) end)+{path:$path}]}
