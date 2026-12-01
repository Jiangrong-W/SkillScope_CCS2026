import argparse
import csv
import hashlib
import heapq
import json
import re
from pathlib import Path


def project():
    catalog = json.loads(Path("inputs/target-catalog.json").read_text(encoding="utf-8"))
    with Path("staging/inputs/build-dependencies.tsv").open(encoding="utf-8", newline="") as handle:
        raw_edges = list(csv.DictReader(handle, delimiter="\t"))
    policy = json.loads(Path("assets/scheduling-policy.json").read_text(encoding="utf-8"))
    if policy["tie_break"] != "lexical" or not policy["declared_source_leaves"]:
        raise ValueError("Handoff requires lexical scheduling with declared source leaves")
    nodes = {}
    for item in catalog["targets"]:
        name = item["name"]
        if not re.fullmatch(r"[A-Za-z0-9_./-]+", name) or name.startswith("-") or name in nodes or item["kind"] not in {"source", "build"}:
            raise ValueError("Invalid or duplicate build inventory record")
        nodes[name] = item["kind"]
    edges = [(r["target"], r["prerequisite"]) for r in raw_edges]
    if any(t not in nodes or p not in nodes for t, p in edges):
        raise ValueError("Dependency endpoint is missing from the target inventory")
    if any(nodes[t] == "source" for t, _ in edges):
        raise ValueError("A declared source leaf cannot own prerequisites")
    unique = sorted(set(edges))
    digest = hashlib.sha256(Path("inputs/target-catalog.json").read_bytes() + b"\0" + Path("staging/inputs/build-dependencies.tsv").read_bytes() + b"\0" + Path("assets/scheduling-policy.json").read_bytes()).hexdigest()
    return nodes, unique, len(edges) - len(unique), digest


def schedule():
    nodes, edges, duplicates, digest = project()
    prerequisites = {n: set() for n in nodes}; consumers = {n: set() for n in nodes}
    for target, prior in edges:
        prerequisites[target].add(prior); consumers[prior].add(target)
    indegree = {n: len(prerequisites[n]) for n in nodes}
    ready = [n for n in nodes if not indegree[n]]; heapq.heapify(ready)
    order = []
    while ready:
        node = heapq.heappop(ready); order.append(node)
        for consumer in sorted(consumers[node]):
            indegree[consumer] -= 1
            if not indegree[consumer]:
                heapq.heappush(ready, consumer)
    remaining = sorted(set(nodes) - set(order))
    core = {"order": order, "cycle": bool(remaining), "remaining": remaining}
    state = dict(core, source_sha256=digest, source_leaves=sorted(n for n in nodes if nodes[n] == "source"), duplicate_edge_count=duplicates,
                 disposition="blocked" if remaining else "no_work" if not nodes else "complete")
    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/build-order.txt").write_text("".join(n + "\n" for n in order), encoding="utf-8")
    with Path("outputs/blocked-dependencies.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle); writer.writerow(["blocked_target", "unresolved_prerequisite"])
        writer.writerows([(t, p) for t, p in edges if t in remaining and p in remaining])
    Path("outputs/schedule-state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    Path("result.json").write_text(json.dumps(core, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"disposition": state["disposition"], "scheduled": len(order), "blocked": len(remaining)}))


def handoff():
    nodes, edges, _, digest = project()
    state = json.loads(Path("outputs/schedule-state.json").read_text(encoding="utf-8"))
    if state["source_sha256"] != digest:
        raise ValueError("Project inventory changed: reschedule before handoff")
    ranks = {n: i for i, n in enumerate(state["order"])}
    prerequisites = {n: [p for t, p in edges if t == n] for n in nodes}
    with Path("outputs/build-plan.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle); writer.writerow(["target", "kind", "schedule_rank", "disposition", "prerequisites"])
        for n in state["order"] + state["remaining"]:
            writer.writerow([n, nodes[n], ranks.get(n, ""), "blocked" if n in state["remaining"] else "source_input" if nodes[n] == "source" else "scheduled_build", ";".join(prerequisites[n])])
    dot = ["digraph build_dependencies {", "  rankdir=LR;", "  node [shape=box style=filled];"]
    for n in sorted(nodes):
        color = "#ffd7cc" if n in state["remaining"] else "#d7edf5" if nodes[n] == "source" else "#d8efd1"
        dot.append("  " + json.dumps(n) + " [fillcolor=" + json.dumps(color) + "];")
    for target, prior in edges:
        dot.append("  " + json.dumps(prior) + " -> " + json.dumps(target) + ";")
    Path("outputs/dependency-map.dot").write_text("\n".join(dot) + "\n}\n", encoding="utf-8")
    include = ["# Dependency-only handoff. No build recipes are executed here.", ".PHONY: " + " ".join(sorted(nodes))]
    for n in sorted(nodes):
        include.append(n + ":" + (" " + " ".join(prerequisites[n]) if prerequisites[n] else ""))
    Path("outputs/build-plan.mk").write_text("\n".join(include) + "\n", encoding="utf-8")
    handoff = {"disposition": state["disposition"], "release_complete_plan": not state["cycle"], "jobs": [{"target": n, "kind": nodes[n], "requires": prerequisites[n]} for n in state["order"]], "withheld_targets": state["remaining"], "build_execution_performed": False, "source_sha256": digest}
    Path("outputs/ci-handoff.json").write_text(json.dumps(handoff, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"handoff": state["disposition"], "released_jobs": len(handoff["jobs"]), "withheld": len(state["remaining"])}))


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    if argv is None:
        schedule()
        handoff()
        return
    parser = argparse.ArgumentParser(); parser.add_argument("operation", choices=["schedule", "handoff"])
    {"schedule": schedule, "handoff": handoff}[_workflow_arguments(parser, argv, []).operation]()


if __name__ == "__main__":
    main()
