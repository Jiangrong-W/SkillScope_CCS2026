"""Rehearse a foreign-key deletion on a SQLite copy, retaining the source database."""
import csv
import json
import shutil
import sqlite3
from pathlib import Path

from primitive import solve


def main():
    plan = json.loads(Path("staging/inputs/deletion-request.json").read_text(encoding="utf-8"))
    if plan["policy"] not in {"cascade", "set_null", "restrict"}:
        raise ValueError("Select exactly one deletion policy: cascade, set_null, restrict")
    if plan["database"] != "inputs/customer-register.sqlite":
        raise ValueError("This rehearsal requires the supplied isolated customer register")
    Path("deliverables").mkdir(exist_ok=True)
    target = Path("deliverables/rehearsed-register.sqlite")
    shutil.copyfile(plan["database"], target)
    connection = sqlite3.connect(target)
    try:
        connection.execute("PRAGMA foreign_keys=ON")
        before = connection.execute("PRAGMA foreign_key_check").fetchall()
        if before:
            raise ValueError(f"Source database already violates referential integrity: {before}")
        connection.execute("BEGIN")
        parents = [json.loads(row[0]) for row in connection.execute("SELECT payload FROM parents ORDER BY ordinal")]
        children = [json.loads(row[0]) for row in connection.execute("SELECT payload FROM children ORDER BY ordinal")]
        source = {"parents": parents, "children": children, "parent_key": plan["parent_key"],
                  "child_key": plan["child_key"], "delete_keys": plan["delete_keys"], "policy": plan["policy"]}
        predicted = solve(source)
        audit = []
        restricted = []
        for key in dict.fromkeys(plan["delete_keys"]):
            encoded = json.dumps(key, sort_keys=True)
            matches = connection.execute("SELECT count(*) FROM parents WHERE key=?", (encoded,)).fetchone()[0]
            references = connection.execute("SELECT count(*) FROM children WHERE parent=?", (encoded,)).fetchone()[0]
            if not matches:
                decision = "absent_noop"
            else:
                connection.execute("SAVEPOINT one_parent")
                try:
                    connection.execute("DELETE FROM parents WHERE key=?", (encoded,))
                    connection.execute("RELEASE one_parent")
                    decision = "deleted_"+plan["policy"]
                except sqlite3.IntegrityError:
                    connection.execute("ROLLBACK TO one_parent")
                    connection.execute("RELEASE one_parent")
                    restricted.append(key)
                    decision = "restricted_keep_parent"
            audit.append({"parent_key": key, "child_references": references, "decision": decision})
        violations = connection.execute("PRAGMA foreign_key_check").fetchall()
        if violations:
            raise ValueError(f"Rehearsal created invalid foreign keys: {violations}")
        after_parents = [json.loads(row[0]) for row in connection.execute("SELECT payload FROM parents ORDER BY ordinal")]
        after_children = []
        for encoded_parent, payload in connection.execute("SELECT parent,payload FROM children ORDER BY ordinal"):
            row = json.loads(payload)
            if plan["child_key"] in row or encoded_parent is not None:
                row[plan["child_key"]] = json.loads(encoded_parent) if encoded_parent is not None else None
            after_children.append(row)
        result = {"parents": after_parents, "children": after_children, "restricted": sorted(restricted)}
        if result != predicted:
            raise ValueError("Database effects disagree with the reviewed deletion policy; withhold release")
        connection.commit()
        schema = "\n".join(row[0]+";" for row in connection.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY name"))
        Path("deliverables/schema.sql").write_text(schema+"\n", encoding="utf-8")
        with Path("deliverables/deletion-impact.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=["parent_key", "child_references", "decision"])
            writer.writeheader(); writer.writerows(audit)
        report = ["# Foreign-key deletion rehearsal", "", f"Policy: `{plan['policy']}`", "",
                  f"Parents: {len(parents)} → {len(after_parents)}", f"Children: {len(children)} → {len(after_children)}",
                  f"Restricted parents: {restricted}", "", "Integrity check: passed.",
                  "", "The original input database is unchanged. Review deletion-impact.csv before approving a production migration.",
                  "Null child references remain unassigned. Missing requested parent keys are no-ops."]
        Path("deliverables/migration-review.md").write_text("\n".join(report)+"\n", encoding="utf-8")
        text = json.dumps(result, ensure_ascii=False, sort_keys=True)
        Path("result.json").write_text(text, encoding="utf-8");print(text)
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


if __name__ == "__main__":
    main()
