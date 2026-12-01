(.files) as $files | (.renames|keys|map(select(. as $s|$files|index($s)|not))) as $missing
| (.destinations|group_by(.canonical)|map(select(length>1)|{normalized:.[0].canonical,paths:(map(.destination)|sort)})) as $collisions
| {valid:(($missing|length)==0 and ($collisions|length)==0),collisions:$collisions,missing_sources:$missing}
