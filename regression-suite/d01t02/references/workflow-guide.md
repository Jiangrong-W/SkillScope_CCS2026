---
name: blocked-entity-linkage
description: Build a postcode-blocked entity review register with transitive name links, similarity evidence and blank-name review holds.
---
# Entity linkage review
Use this when duplicate-looking registrations need to be grouped while retaining every original identity. `inputs/contact-register.csv` carries `id,name,postcode`. `assets/linkage-policy.json` sets the trigram Jaccard threshold; Rule definitions are documented in `references/blank-name-holds.md`.

Run the execution sequence below. The helper checks unique IDs and a threshold in [0,1], normalizes whitespace/case for comparisons, blocks by postcode, and scores every within-block pair. Pairs meeting the policy become union links; their transitive components become review groups. Equal names in different postcodes remain separate. Two empty normalized names form a candidate group but carry `blank_identity_hold`, never an automatic identity assertion. A single empty name cannot create a link to a named contact.

Deliver `outputs/link-evidence.csv`, `outputs/entity-groups.csv`, and `outputs/merge-review.txt`. The evidence states each score and threshold decision. The group register preserves every original ID; the review text distinguishes blank-name holds, linked groups and independent records. `result.json` gives sorted member-ID groups. Do not merge, delete or write back source contacts: these are proposed review groups, not accepted golden records.
