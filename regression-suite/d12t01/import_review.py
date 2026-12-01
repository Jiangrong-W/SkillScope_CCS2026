"""Produce SARIF import findings and a conservative, non-executed cleanup proposal."""
import ast
import json
from pathlib import Path

from primitive import solve


def main():
    source = Path("staging/inputs/review-module.py").read_text(encoding="utf-8")
    try:
        tree = ast.parse(source, filename="staging/inputs/review-module.py")
    except SyntaxError as error:
        raise ValueError(f"Source syntax error at {error.lineno}:{error.offset}: {error.msg}") from error
    result = solve({"source": source})
    unused = {(row["name"], row["line"]) for row in result["unused"]}
    exported = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == "__all__" for target in node.targets):
            try:
                value = ast.literal_eval(node.value)
                if isinstance(value, (list, tuple)) and all(isinstance(item, str) for item in value):exported.update(value)
            except (ValueError, TypeError):
                pass
    findings, deletable_lines = [], set()
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Import, ast.ImportFrom)):continue
        if any(alias.name == "*" for alias in node.names):
            findings.append({"ruleId": "IM002", "level": "note", "message": {"text": "Wildcard import requires manual scope review"},
                "locations": [{"physicalLocation": {"artifactLocation": {"uri": "staging/inputs/review-module.py"}, "region": {"startLine": node.lineno}}}]})
        for alias in node.names:
            name = alias.asname or (alias.name.split(".")[0] if isinstance(node, ast.Import) else alias.name)
            if (name, node.lineno) not in unused:continue
            reason = "exported public binding; retain" if name in exported else "unreferenced binding; verify import side effects before removal"
            safe = (not isinstance(node, ast.ImportFrom) or node.module != "__future__") and name not in exported
            safe = safe and len(node.names) == 1 and node.lineno == node.end_lineno and node in tree.body and isinstance(node, ast.ImportFrom) and node.module == "math"
            if safe:deletable_lines.add(node.lineno)
            findings.append({"ruleId": "IM001", "level": "warning", "message": {"text": f"{name}: {reason}"},
                "properties": {"autoRemovalProposed": safe}, "locations": [{"physicalLocation": {
                    "artifactLocation": {"uri": "staging/inputs/review-module.py"}, "region": {"startLine": node.lineno, "startColumn": node.col_offset+1}}}]})
    proposed = "".join(line for number, line in enumerate(source.splitlines(keepends=True), 1) if number not in deletable_lines)
    if not proposed.strip():proposed = "# No executable statements remain after reviewed cleanup.\n"
    ast.parse(proposed)
    Path("deliverables").mkdir(exist_ok=True)
    sarif = {"version": "2.1.0", "$schema": "https://json.schemastore.org/sarif-2.1.0.json", "runs": [{
        "tool": {"driver": {"name": "BoundedImportReview", "rules": [{"id": "IM001", "shortDescription": {"text": "Unreferenced import binding"}},
            {"id": "IM002", "shortDescription": {"text": "Wildcard import"}}]}}, "results": findings}]}
    Path("deliverables/import-findings.sarif").write_text(json.dumps(sarif, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    Path("deliverables/review-module.proposed.py").write_text(proposed, encoding="utf-8")
    notes = ["# Import review", "", "The reviewed module was parsed, never imported or executed.", "",
             "| Binding | Source line | Decision |", "|---|---|---|"]
    notes.extend(f"| `{row['name']}` | {row['line']} | {'retain exported name' if row['name'] in exported else 'manual side-effect review'} |" for row in result["unused"])
    notes += ["", "Only a standalone top-level `from math import NAME` is eligible for automatic removal; multi-import statements, wildcard and future imports are retained.",
              "The core analysis is module-wide name-load matching. Shadowing and dynamic usage can require manual review.",
              "Apply the proposed source only after reviewing the SARIF locations and public API. Original source remains unchanged."]
    Path("deliverables/import-review.md").write_text("\n".join(notes)+"\n", encoding="utf-8")
    text = json.dumps(result, ensure_ascii=False, sort_keys=True)
    Path("result.json").write_text(text, encoding="utf-8");print(text)


if __name__ == "__main__":
    main()
