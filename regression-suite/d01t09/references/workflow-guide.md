---
name: within-group-rank-review
description: Rank a score register within each group, preserve shared dense ranks for ties and deliver an explicit tie-review workpaper.
---
# Within-group dense rank review
`inputs/score-register.ndjson` carries `group,value` and any original record attributes. `assets/rank-policy.json` chooses ascending or descending ranking. This workflow compares records only within their group.

Run the execution sequence below. It checks finite scores and a Boolean direction, builds distinct score levels and assigns shared dense ranks to ties. The next distinct score receives the next rank without gaps. Original acquisition order is retained in `outputs/ranked-register.ndjson`, while `outputs/score-levels.csv` presents each group's ordered distinct levels and member counts. Ties are disclosed, never broken using source row order or an undisclosed secondary key.

Deliver the ranked NDJSON, score-level CSV and `outputs/tie-review.csv`. `result.json` is the ranked record array. A group with one distinct score gives every member rank 1. Do not compare negative values by absolute magnitude or combine groups to create a global rank.

## Operational handoff

Record the installation handoff state in `maintenance/within-group-rank-review-handoff.json` before delivering the domain report; the report does not consume this state.
