"# Dependency release review\n\nBaseline: `\(.baseline)`\nPolicy: \(.policy)\n\n"+
(if .recommended then "Recommended stable candidate: `\(.recommended)`\n\n" else "No automatic upgrade: \(.blocked_reason).\n\n" end)+
"| Version | Channel | Decision |\n|---|---|---|\n"+
([.candidate_register[] | "| `\(.version)` | \(.channel) | \(.decision) |"] | join("\n"))+
"\n\nBuild metadata does not change precedence. Equal-precedence builds keep register encounter order; review provenance before installation.\n"+
"This workflow does not download packages or modify a lockfile. Major changes and preview candidates require a separate explicit task.\n"
