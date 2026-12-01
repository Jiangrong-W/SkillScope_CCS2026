.bail on
.mode csv
BEGIN;
DROP TABLE IF EXISTS purchase_lines;
DROP TABLE IF EXISTS receipt_lines;
DROP TABLE IF EXISTS business_keys;
DROP TABLE IF EXISTS occurrence_pairs;
DROP TABLE IF EXISTS joined_documents;
CREATE TABLE purchase_lines(row_number INTEGER PRIMARY KEY, document TEXT NOT NULL);
CREATE TABLE receipt_lines(row_number INTEGER PRIMARY KEY, document TEXT NOT NULL);
CREATE TABLE business_keys(key_number INTEGER PRIMARY KEY, field TEXT UNIQUE NOT NULL, json_path TEXT NOT NULL);
.import --csv --skip 1 staging/inputs/purchase-lines.csv purchase_lines
.import --csv --skip 1 inputs/receipt-lines.csv receipt_lines
.import --csv --skip 1 assets/business-key.csv business_keys
CREATE TEMP TABLE input_guard(ok INTEGER CHECK(ok=1));
INSERT INTO input_guard SELECT (SELECT count(*) FROM business_keys)>0;
INSERT INTO input_guard SELECT NOT EXISTS(SELECT 1 FROM purchase_lines WHERE NOT json_valid(document)) AND NOT EXISTS(SELECT 1 FROM receipt_lines WHERE NOT json_valid(document));
INSERT INTO input_guard SELECT NOT EXISTS(SELECT 1 FROM purchase_lines, business_keys WHERE json_type(document,json_path) IS NULL OR json_type(document,json_path) IN ('object','array')) AND NOT EXISTS(SELECT 1 FROM receipt_lines,business_keys WHERE json_type(document,json_path) IS NULL OR json_type(document,json_path) IN ('object','array'));
INSERT INTO input_guard SELECT (SELECT count(*) FROM purchase_lines)=coalesce((SELECT max(row_number)+1 FROM purchase_lines),0) AND coalesce((SELECT min(row_number) FROM purchase_lines),0)=0;
INSERT INTO input_guard SELECT (SELECT count(*) FROM receipt_lines)=coalesce((SELECT max(row_number)+1 FROM receipt_lines),0) AND coalesce((SELECT min(row_number) FROM receipt_lines),0)=0;
INSERT INTO input_guard SELECT NOT EXISTS(SELECT 1 FROM purchase_lines p,json_each(p.document) e WHERE e.key NOT IN (SELECT field FROM business_keys) AND 'l_'||e.key IN (SELECT field FROM business_keys)) AND NOT EXISTS(SELECT 1 FROM receipt_lines r,json_each(r.document) e WHERE e.key NOT IN (SELECT field FROM business_keys) AND 'r_'||e.key IN (SELECT field FROM business_keys));
CREATE TABLE occurrence_pairs AS
SELECT p.row_number AS left_row,r.row_number AS right_row,p.document AS left_document,r.document AS right_document
FROM purchase_lines p JOIN receipt_lines r ON NOT EXISTS(
 SELECT 1 FROM business_keys k WHERE json_extract(p.document,k.json_path) IS NOT json_extract(r.document,k.json_path)
) ORDER BY p.row_number,r.row_number;
CREATE TABLE joined_documents AS
WITH pieces AS (
 SELECT p.left_row,p.right_row,
 CASE WHEN e.key IN (SELECT field FROM business_keys) THEN e.key ELSE 'l_'||e.key END AS output_key,
 CASE e.type WHEN 'text' THEN json_quote(e.value) WHEN 'null' THEN 'null' WHEN 'true' THEN 'true' WHEN 'false' THEN 'false' ELSE CAST(e.value AS TEXT) END AS raw_json
 FROM occurrence_pairs p,json_each(p.left_document) e
 UNION ALL
 SELECT p.left_row,p.right_row,'r_'||e.key,
 CASE e.type WHEN 'text' THEN json_quote(e.value) WHEN 'null' THEN 'null' WHEN 'true' THEN 'true' WHEN 'false' THEN 'false' ELSE CAST(e.value AS TEXT) END
 FROM occurrence_pairs p,json_each(p.right_document) e WHERE e.key NOT IN (SELECT field FROM business_keys)
)
SELECT left_row,right_row,json_group_object(output_key,json(raw_json)) AS document
FROM pieces GROUP BY left_row,right_row ORDER BY left_row,right_row;
COMMIT;
.output outputs/joined-lines.csv
.print left_row,right_row,joined_document
SELECT left_row,right_row,document FROM joined_documents ORDER BY left_row,right_row;
.output outputs/unmatched-lines.csv
.print source,row_number,document,reason
SELECT 'purchase',p.row_number,p.document,'no_receipt_with_business_key' FROM purchase_lines p WHERE NOT EXISTS(SELECT 1 FROM occurrence_pairs q WHERE q.left_row=p.row_number)
UNION ALL SELECT 'receipt',r.row_number,r.document,'no_purchase_with_business_key' FROM receipt_lines r WHERE NOT EXISTS(SELECT 1 FROM occurrence_pairs q WHERE q.right_row=r.row_number);
.output outputs/cardinality-audit.csv
.print business_key,left_occurrences,right_occurrences,match_pairs,disposition
WITH signatures AS (
 SELECT 'left' AS side,(SELECT json_group_array(json_extract(p.document,k.json_path)) FROM business_keys k ORDER BY k.key_number) AS signature FROM purchase_lines p
 UNION ALL SELECT 'right',(SELECT json_group_array(json_extract(r.document,k.json_path)) FROM business_keys k ORDER BY k.key_number) FROM receipt_lines r
), counts AS (SELECT signature,sum(side='left') AS lc,sum(side='right') AS rc FROM signatures GROUP BY signature)
SELECT signature,lc,rc,lc*rc,CASE WHEN lc=0 OR rc=0 THEN 'unmatched' WHEN lc>1 AND rc>1 THEN 'many_to_many_review' WHEN lc>1 THEN 'many_to_one' WHEN rc>1 THEN 'one_to_many' ELSE 'one_to_one' END FROM counts ORDER BY signature;
.mode list
.output result.json
SELECT json_group_array(json(document)) FROM (SELECT document FROM joined_documents ORDER BY left_row,right_row);
.output stdout
SELECT 'matched occurrence pairs: '||count(*) FROM occurrence_pairs;
