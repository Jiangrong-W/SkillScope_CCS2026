def trimmed: gsub("^\\s+|\\s+$";"");
. as $s|(.text|split("")) as $chars|
([range(0;($chars|length)) as $i|select(any($s.abbreviations[]; . as $abbr|($abbr|length)>0 and any(range(0;($chars|length)); . as $start|($s.text[$start:($start+($abbr|length))]==$abbr) and $i>=$start and $i<$start+($abbr|length))))|$i]) as $protected|
reduce range(0;($chars|length)) as $i ({start:0,skip:-1,sentences:[]};
 if $i<=.skip then .
 elif ([".","!","?"]|index($chars[$i]))!=null and ($protected|index($i))==null and (($chars[$i]=="." and $i>0 and $i+1<($chars|length) and ($chars[$i-1]|test("^[0-9]$")) and ($chars[$i+1]|test("^[0-9]$")))|not) then
 ([range($i;($chars|length)) as $j|select(([".","!","?"]|index($chars[$j]))==null)|$j]|first//($chars|length)) as $stop|($s.text[.start:$stop]|trimmed) as $segment|
 .sentences += (if $segment=="" then [] else [$segment] end)|.start=$stop|.skip=$stop-1
 else . end)|($s.text[.start:]|trimmed) as $tail|.sentences += (if $tail=="" then [] else [$tail] end)|
{core:{sentences:.sentences},cues:[.sentences|to_entries[]|{cue:(.key+1),text:.value,characters:(.value|length),review:(if (.value|test("[.!?]$")) then "complete_sentence" else "trailing_fragment" end)}],glossary:$s.abbreviations}
