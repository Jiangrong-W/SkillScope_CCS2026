. as $s|[.commits[]|. as $raw|try capture("^(?<type>\\w+)(?:\\([^)]*\\))?(?<bang>!)?:\\s*(?<message>[^\\n]*)") catch null|select(.!=null)|. + {breaking:((.bang//"")=="!" or ($raw|test("(^|\\n)BREAKING CHANGE:")))}] as $parsed|
{features:[$parsed[]|select(.type=="feat")|.message],fixes:[$parsed[]|select(.type=="fix")|.message],breaking:[$parsed[]|select(.breaking)|.message]} as $core|
($core+{bump:(if ($core.breaking|length)>0 then "major" elif ($core.features|length)>0 then "minor" elif ($core.fixes|length)>0 then "patch" else "none" end)}) as $result|
{core:$result,review:{parsed_commits:($parsed|length),total_commits:($s.commits|length),unparsed_messages:[ $s.commits[]|select(test("^\\w+(?:\\([^)]*\\))?!?:\\s*")|not)],publish_version_automatically:false},parsed:$parsed}
