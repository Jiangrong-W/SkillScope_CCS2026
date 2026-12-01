# Compare numeric core components, prerelease identifiers and stable release precedence.
def semver:
  if type != "string" then error("Every version must be a string") else . end
  | (capture("^(?<major>0|[1-9][0-9]*)\\.(?<minor>0|[1-9][0-9]*)\\.(?<patch>0|[1-9][0-9]*)(?:-(?<pre>[0-9A-Za-z-]+(?:\\.[0-9A-Za-z-]+)*))?(?:\\+(?<build>[0-9A-Za-z-]+(?:\\.[0-9A-Za-z-]+)*))?$") // error("Invalid semantic version"))
  | .major |= tonumber | .minor |= tonumber | .patch |= tonumber
  | .pre = (if .pre then (.pre | split(".")) else [] end)
  | if any(.pre[]; test("^0[0-9]+$")) then error("Numeric prerelease identifiers cannot have leading zeroes") else . end;
def precedence:
  semver | [.major, .minor, .patch, (if .pre | length == 0 then 1 else 0 end),
    (.pre | map(if test("^[0-9]+$") then [0, tonumber] else [1, .] end))];
if (.versions | type) != "array" then error("The release register needs a versions array")
elif any(.versions[]; type != "string") then error("All release tags must be strings")
else
  .versions | to_entries
  | map(. + {precedence: (.value | precedence)})
  | if length == 0 then {versions: []}
    else sort_by([.precedence, .key]) | {versions: map(.value)} end
end
