import csv
import json
import math
import re
from pathlib import Path

def capability_coverage_register_core(data):
    groups={}
    for p in data['pairs']:groups.setdefault(p['entity'],set()).add(p['attribute'])
    required=set(data['required']);return sorted(e for e,a in groups.items() if required<=a)


with Path("staging/inputs/capability-evidence.ndjson").open(encoding="utf-8") as h:
    pairs=[json.loads(line) for line in h if line.strip()]
required=json.loads(Path("assets/required-capabilities.json").read_text())
result=capability_coverage_register_core({"pairs":pairs,"required":required});coverage={}
for p in pairs:coverage.setdefault(p["entity"],set()).add(p["attribute"])
Path("outputs").mkdir(exist_ok=True)
Path("outputs/qualified-entities.ndjson").write_text("".join(json.dumps({"entity":e},ensure_ascii=False)+"\n" for e in result))
with Path("outputs/coverage-gaps.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["entity","required_count","covered_required_count","missing_capabilities","disposition"])
    for entity in sorted(coverage):
        missing=sorted(set(required)-coverage[entity]);w.writerow([json.dumps(entity),len(set(required)),len(set(required)&coverage[entity]),json.dumps(missing),"qualified" if not missing else "withheld"])
control={"observed_entities":len(coverage),"evidence_lines":len(pairs),"distinct_evidence":sum(len(v) for v in coverage.values()),"duplicate_evidence":len(pairs)-sum(len(v) for v in coverage.values()),"empty_requirement":not required}
Path("outputs/evidence-control.json").write_text(json.dumps(control,indent=2)+"\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
