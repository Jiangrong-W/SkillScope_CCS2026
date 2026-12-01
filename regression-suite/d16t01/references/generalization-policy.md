# Generalization and withholding policy

Age level 0 preserves age as text, level 1 gives the containing ten-year bucket, and level 2 uses `*`. ZIP level 0 preserves the supplied text, level 1 preserves its first three characters followed by `**`, and level 2 uses `*`.

For each joint level, count records sharing both generalized fields. Every populated group must have at least k records. Select minimum age_level+zip_level, breaking ties by age_level then zip_level. Input order is retained in the release. If k exceeds the population, even complete generalization cannot release records. The empty population is vacuously eligible and releases zero rows.

Only age and ZIP are assessed. This policy does not assess l-diversity, t-closeness, external linkage, consent or statutory obligations. Read the candidate audit and review before sharing the release.
