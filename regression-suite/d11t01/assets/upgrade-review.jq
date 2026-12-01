def core: split("+")[0] | split("-")[0] | split(".") | map(tonumber);
def prerelease: split("+")[0] | contains("-");
.versions as $versions
| {baseline: "1.0.0", policy: "same-major-stable-only",
   candidate_register: [$versions[] | {version: ., channel: (if prerelease then "preview" else "stable" end),
     decision: (if prerelease then "defer_prerelease" elif (core[0]) != 1 then "major_change_manual_review" else "eligible_same_major" end)}],
   recommended: ([$versions[] | select((prerelease | not) and (core[0]) == 1)] | last // null),
   equal_precedence_build_tags: [$versions | group_by(split("+")[0])[] | select(length > 1)],
   blocked_reason: (if [$versions[] | select((prerelease | not) and (core[0]) == 1)] | length == 0
     then "No stable same-major release; retain current dependency and request a release candidate review" else null end)}
