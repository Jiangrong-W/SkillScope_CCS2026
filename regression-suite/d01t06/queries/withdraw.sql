.bail on
.mode csv
BEGIN;
DROP TABLE IF EXISTS received;
DROP TABLE IF EXISTS withdrawn;
DROP TABLE IF EXISTS received_occurrences;
DROP TABLE IF EXISTS withdrawal_occurrences;
CREATE TABLE received(row_number INTEGER PRIMARY KEY,document TEXT);
CREATE TABLE withdrawn(row_number INTEGER PRIMARY KEY,document TEXT);
.import --csv --skip 1 staging/inputs/received-records.csv received
.import --csv --skip 1 inputs/withdrawal-records.csv withdrawn
CREATE TEMP TABLE input_guard(ok INTEGER CHECK(ok=1));
INSERT INTO input_guard SELECT NOT EXISTS(SELECT 1 FROM received WHERE NOT json_valid(document)) AND NOT EXISTS(SELECT 1 FROM withdrawn WHERE NOT json_valid(document));
INSERT INTO input_guard SELECT NOT EXISTS(SELECT 1 FROM received WHERE json(document)!=document) AND NOT EXISTS(SELECT 1 FROM withdrawn WHERE json(document)!=document);
INSERT INTO input_guard SELECT (SELECT count(*) FROM received)=coalesce((SELECT max(row_number)+1 FROM received),0) AND coalesce((SELECT min(row_number) FROM received),0)=0;
INSERT INTO input_guard SELECT (SELECT count(*) FROM withdrawn)=coalesce((SELECT max(row_number)+1 FROM withdrawn),0) AND coalesce((SELECT min(row_number) FROM withdrawn),0)=0;
CREATE TABLE received_occurrences AS SELECT *,row_number() OVER(PARTITION BY document ORDER BY row_number) AS occurrence FROM received;
CREATE TABLE withdrawal_occurrences AS SELECT *,row_number() OVER(PARTITION BY document ORDER BY row_number) AS occurrence FROM withdrawn;
COMMIT;
.output outputs/withdrawal-pairs.csv
.print received_row,withdrawal_row,document,occurrence
SELECT r.row_number,w.row_number,r.document,r.occurrence FROM received_occurrences r JOIN withdrawal_occurrences w USING(document,occurrence) ORDER BY w.row_number;
.output outputs/excess-withdrawals.csv
.print withdrawal_row,document,occurrence,reason
SELECT w.row_number,w.document,w.occurrence,'withdrawal_exceeds_received_occurrences' FROM withdrawal_occurrences w LEFT JOIN received_occurrences r USING(document,occurrence) WHERE r.row_number IS NULL ORDER BY w.row_number;
.mode list
.output outputs/remaining-records.ndjson
SELECT r.document FROM received_occurrences r LEFT JOIN withdrawal_occurrences w USING(document,occurrence) WHERE w.row_number IS NULL ORDER BY r.row_number;
.output result.json
SELECT json_group_array(json(document)) FROM (SELECT r.document FROM received_occurrences r LEFT JOIN withdrawal_occurrences w USING(document,occurrence) WHERE w.row_number IS NULL ORDER BY r.row_number);
.output stdout
SELECT 'Remaining receipt occurrences: '||count(*) FROM received_occurrences r LEFT JOIN withdrawal_occurrences w USING(document,occurrence) WHERE w.row_number IS NULL;
