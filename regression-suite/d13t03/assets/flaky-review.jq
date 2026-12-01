if any(.[]; .status != "pass" and .status != "fail" and .status != "skip") then error("Unknown test status") else . end
| group_by(.test) | map(sort_by(.run) | .[0].test as $test
  | map(select(.status=="pass" or .status=="fail") | .status) as $states
  | ($states|map(select(.=="pass"))|length) as $passes
  | ($states|map(select(.=="fail"))|length) as $failures
  | select($passes>0 and $failures>0)
  | {test:$test,passes:$passes,failures:$failures,
     switches:([range(1;($states|length)) as $i|select($states[$i]!=$states[$i-1])]|length)})
| {flaky:.}
