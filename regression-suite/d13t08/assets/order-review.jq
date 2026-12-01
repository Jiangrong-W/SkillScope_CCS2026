[.[] | . as $pair | ($pair.forward|keys[]) as $test | select($pair.reverse|has($test))
 | {test:$test,changed:($pair.forward[$test]!=$pair.reverse[$test])}]
| group_by(.test) | map(.[0].test as $test | length as $observed
  | (map(select(.changed))|length) as $changed | select($changed>0)
  | {test:$test,changed_pairs:$changed,observed_pairs:$observed}) | {sensitive:.}
