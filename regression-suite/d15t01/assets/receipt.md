# Artifact inclusion verification receipt

Decision: **$decision**

- Artifact: `$artifact`
- Delivered bytes: $size
- Proof levels: $levels
- Supplied root: `$root`
- Computed root: `$computed`

The artifact was checked without unpacking or contacting a service. A match establishes inclusion consistency with the supplied root. Root publisher identity, freshness and delivery authorization remain separate checks.

The per-level calculation is recorded in `proof-trace.csv`.
