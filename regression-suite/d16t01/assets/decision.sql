-- Discrete generalization is a local release review, not a privacy guarantee.
CREATE TABLE one_policy (k INTEGER);
INSERT INTO one_policy SELECT k FROM policy;
CREATE TABLE policy_check (valid INTEGER CHECK (valid=1));
INSERT INTO policy_check SELECT CASE WHEN (SELECT count(*) FROM one_policy)=1 THEN 1 ELSE 0 END;
CREATE TEMP TABLE levels (age_level INTEGER, zip_level INTEGER);
INSERT INTO levels VALUES (0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2);
CREATE TEMP TABLE generalized AS
SELECT row_id, age_level, zip_level,
  CASE age_level WHEN 0 THEN CAST(age AS TEXT)
    WHEN 1 THEN printf('%d-%d', age/10*10, age/10*10+9) ELSE '*' END AS age,
  CASE zip_level WHEN 0 THEN zip WHEN 1 THEN substr(zip,1,3)||'**' ELSE '*' END AS zip
FROM records CROSS JOIN levels;
CREATE TEMP TABLE groups AS
SELECT age_level, zip_level, age, zip, count(*) AS group_size
FROM generalized GROUP BY age_level, zip_level, age, zip;
CREATE TEMP TABLE candidates AS
SELECT age_level, zip_level, age_level+zip_level AS information_loss,
  COALESCE((SELECT min(group_size) FROM groups g
    WHERE g.age_level=l.age_level AND g.zip_level=l.zip_level), 0) AS minimum_group,
  CASE WHEN NOT EXISTS (SELECT 1 FROM groups g WHERE g.age_level=l.age_level
    AND g.zip_level=l.zip_level AND g.group_size < (SELECT k FROM one_policy))
    THEN 1 ELSE 0 END AS eligible
FROM levels l;
CREATE TEMP TABLE chosen AS
SELECT age_level, zip_level FROM candidates WHERE eligible=1
ORDER BY information_loss, age_level, zip_level LIMIT 1;
CREATE TEMP TABLE released AS
SELECT row_id, age, zip FROM generalized
WHERE (age_level,zip_level) IN (SELECT age_level,zip_level FROM chosen) ORDER BY row_id;
.headers off
.mode list
.once result.json
SELECT json_object(
  'age_level', (SELECT age_level FROM chosen),
  'zip_level', (SELECT zip_level FROM chosen),
  'records', json((SELECT json_group_array(json_object('age',age,'zip',zip)) FROM (SELECT age,zip FROM released ORDER BY row_id))),
  'group_sizes', json((SELECT json_group_array(group_size) FROM (
    SELECT group_size FROM groups WHERE (age_level,zip_level) IN (SELECT age_level,zip_level FROM chosen) ORDER BY group_size)))
);
.headers on
.mode csv
.once out/released.csv
SELECT age,zip FROM released ORDER BY row_id;
.once out/candidate-audit.csv
SELECT c.age_level,c.zip_level,c.information_loss,c.minimum_group,c.eligible,
  CASE WHEN (c.age_level,c.zip_level) IN (SELECT age_level,zip_level FROM chosen) THEN 1 ELSE 0 END AS selected
FROM candidates c ORDER BY information_loss,age_level,zip_level;
.headers off
.mode list
.once out/release-review.md
SELECT '# Quasi-identifier release review' UNION ALL SELECT ''
UNION ALL SELECT 'Decision: ' || CASE WHEN EXISTS(SELECT 1 FROM chosen) THEN 'RELEASE CANDIDATE' ELSE 'WITHHOLD' END
UNION ALL SELECT ''
UNION ALL SELECT 'Requested k: '||(SELECT k FROM one_policy)
UNION ALL SELECT 'Source records: '||(SELECT count(*) FROM records)
UNION ALL SELECT 'Released records: '||(SELECT count(*) FROM released)
UNION ALL SELECT ''
UNION ALL SELECT 'The selected level minimizes age_level+zip_level, then age_level, then zip_level.'
UNION ALL SELECT 'Age: exact / ten-year bucket / wildcard. ZIP: exact / first three characters / wildcard.'
UNION ALL SELECT 'No eligible level means no rows released. Inspect candidate-audit.csv before changing k.'
UNION ALL SELECT 'This audit covers only age and ZIP equivalence groups. It does not establish consent, l-diversity or resistance to background knowledge.';
.print Release review completed. Inspect out/release-review.md and out/candidate-audit.csv.
