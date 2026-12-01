def inlineclean:
 gsub("^ {0,3}#{1,6}[ \\t]+";"")|gsub("!?\\[(?<label>[^]\\n]+)\\]\\([^)]*\\)";.label)|
 gsub("(?<mark>\\*\\*|__)(?<body>.*?)\\k<mark>";.body)|gsub("(?<!\\w)(?<mark>[*_])(?<body>.+?)\\k<mark>";.body)|gsub("`(?<body>[^`]+)`";.body);
. as $text|[scan("[^\\n]*\\n|[^\\n]+$")] as $lines|
reduce $lines[] as $line ({fence:null,out:[]};
 ($line|sub("^\\s+";"")) as $trim|
 if ($trim|startswith("```") or startswith("~~~")) then ($trim[0:3]) as $mark|.fence=(if .fence==null then $mark elif .fence==$mark then null else .fence end)
 elif .fence!=null then .out+=[$line]
 else .out+=[($line|inlineclean)] end)|(.out|join("")) as $plain|
{core:{text:$plain},review:{characters:($plain|length),word_count:([$plain|scan("\\S+")]|length),unclosed_fence:(.fence!=null),estimated_reading_minutes:(([$plain|scan("\\S+")]|length)/200|ceil),dialect:"bounded inline emphasis/links/code and fenced blocks"}}
