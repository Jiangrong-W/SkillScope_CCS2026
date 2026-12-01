.bail on
.mode csv
BEGIN;
DROP TABLE IF EXISTS period_journal;
DROP TABLE IF EXISTS opening_balances;
DROP TABLE IF EXISTS account_catalog;
DROP TABLE IF EXISTS period_totals;
DROP TABLE IF EXISTS closing_balances;
CREATE TABLE period_journal(account TEXT NOT NULL,debit INTEGER NOT NULL CHECK(typeof(debit)='integer' AND debit>=0),credit INTEGER NOT NULL CHECK(typeof(credit)='integer' AND credit>=0));
CREATE TABLE opening_balances(account TEXT PRIMARY KEY,opening_signed INTEGER NOT NULL CHECK(typeof(opening_signed)='integer'));
CREATE TABLE account_catalog(account TEXT PRIMARY KEY);
.import --csv --skip 1 staging/inputs/period-journal.csv period_journal
.import --csv --skip 1 inputs/opening-balances.csv opening_balances
.import --csv --skip 1 assets/account-catalog.csv account_catalog
CREATE TEMP TABLE input_guard(ok INTEGER CHECK(ok=1));
INSERT INTO input_guard SELECT NOT EXISTS(SELECT 1 FROM period_journal p LEFT JOIN account_catalog c USING(account) WHERE c.account IS NULL OR p.account='') AND NOT EXISTS(SELECT 1 FROM opening_balances o LEFT JOIN account_catalog c USING(account) WHERE c.account IS NULL OR o.account='');
CREATE TABLE period_totals AS SELECT account,sum(debit) AS debit,sum(credit) AS credit,max(sum(debit)-sum(credit),0) AS net_debit,max(sum(credit)-sum(debit),0) AS net_credit FROM period_journal GROUP BY account;
CREATE TABLE closing_balances AS SELECT c.account,coalesce(o.opening_signed,0) AS opening_signed,coalesce(p.debit,0) AS period_debit,coalesce(p.credit,0) AS period_credit,coalesce(o.opening_signed,0)+coalesce(p.debit,0)-coalesce(p.credit,0) AS closing_signed FROM account_catalog c LEFT JOIN opening_balances o USING(account) LEFT JOIN period_totals p USING(account) ORDER BY c.account;
COMMIT;
.output outputs/closing-trial-balance.csv
.print account,opening_signed,period_debit,period_credit,closing_debit,closing_credit
SELECT account,opening_signed,period_debit,period_credit,max(closing_signed,0),max(-closing_signed,0) FROM closing_balances ORDER BY account;
.output outputs/period-account-movements.csv
.print account,debit,credit,net_debit,net_credit
SELECT account,debit,credit,net_debit,net_credit FROM period_totals ORDER BY account;
.output outputs/close-control.csv
.print opening_signed_total,period_debit_total,period_credit_total,closing_signed_total,rollforward_difference,disposition
SELECT coalesce(sum(opening_signed),0),coalesce(sum(period_debit),0),coalesce(sum(period_credit),0),coalesce(sum(closing_signed),0),coalesce(sum(closing_signed-opening_signed-period_debit+period_credit),0),CASE WHEN count(*)=0 THEN 'no_work' WHEN sum(closing_signed)=0 THEN 'balanced_close_review' ELSE 'hold_unbalanced_close' END FROM closing_balances;
.mode list
.output outputs/period-close-note.txt
SELECT 'Registered accounts: '||count(*)||char(10)||'Closing debit total: '||coalesce(sum(max(closing_signed,0)),0)||char(10)||'Closing credit total: '||coalesce(sum(max(-closing_signed,0)),0)||char(10)||CASE WHEN count(*)=0 THEN 'No work: empty period inventory.' WHEN sum(closing_signed)=0 THEN 'Arithmetic close balanced; account coding still needs review.' ELSE 'HOLD: closing debit/credit totals differ. No balancing entry invented.' END FROM closing_balances;
.output result.json
SELECT json_object('accounts',json((SELECT json_group_array(json(document)) FROM (SELECT json_object('account',account,'debit',debit,'credit',credit,'net_debit',net_debit,'net_credit',net_credit) AS document FROM period_totals ORDER BY account))),'total_debit',coalesce((SELECT sum(debit) FROM period_journal),0),'total_credit',coalesce((SELECT sum(credit) FROM period_journal),0));
.output stdout
SELECT 'Closing accounts reviewed: '||count(*) FROM closing_balances;
