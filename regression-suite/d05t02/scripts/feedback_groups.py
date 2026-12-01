import argparse
import csv
import hashlib
import html
import json
from pathlib import Path


def graph_register():
    with Path("inputs/node-register.csv").open(encoding="utf-8", newline="") as handle:
        nodes = [row["node_id"] for row in csv.DictReader(handle)]
    with Path("staging/inputs/directed-links.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(nodes) != len(set(nodes)) or any(not n for n in nodes):
        raise ValueError("Node identities must be nonempty and unique")
    if len(nodes) > 500:
        raise ValueError("Local review supports at most 500 registered nodes")
    edges = [(r["from_node"], r["to_node"]) for r in rows]
    if any(u not in nodes or v not in nodes for u, v in edges):
        raise ValueError("Relation references an undeclared node")
    unique = sorted(set(edges))
    digest = hashlib.sha256(Path("inputs/node-register.csv").read_bytes() + b"\0" + Path("staging/inputs/directed-links.csv").read_bytes()).hexdigest()
    return sorted(nodes), unique, len(edges) - len(unique), digest


def components():
    nodes, edges, duplicate_count, digest = graph_register()
    adjacent = {n: [] for n in nodes}
    for u, v in edges:
        adjacent[u].append(v)
    indices, low, stack, active, groups = {}, {}, [], set(), []
    def visit(node):
        indices[node] = low[node] = len(indices)
        stack.append(node); active.add(node)
        for neighbor in adjacent[node]:
            if neighbor not in indices:
                visit(neighbor); low[node] = min(low[node], low[neighbor])
            elif neighbor in active:
                low[node] = min(low[node], indices[neighbor])
        if low[node] == indices[node]:
            group = []
            while True:
                member = stack.pop(); active.remove(member); group.append(member)
                if member == node:
                    break
            groups.append(sorted(group))
    for node in nodes:
        if node not in indices:
            visit(node)
    groups.sort()
    members = {n: "C" + str(i + 1).zfill(3) for i, group in enumerate(groups) for n in group}
    classified = []
    for i, group in enumerate(groups):
        feedback = len(group) > 1 or (group[0], group[0]) in edges
        classified.append({"component_id": "C" + str(i + 1).zfill(3), "members": group,
                           "classification": "mutual_feedback" if len(group) > 1 else "self_loop" if feedback else "ordinary_singleton"})
    Path("outputs").mkdir(exist_ok=True)
    with Path("outputs/node-components.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle); writer.writerow(["node_id", "component_id", "classification"])
        classifications = {c["component_id"]: c["classification"] for c in classified}
        for n in nodes:
            writer.writerow([n, members[n], classifications[members[n]]])
    index = {"source_sha256": digest, "node_count": len(nodes), "relation_count": len(edges), "duplicate_relation_count": duplicate_count, "components": classified}
    Path("outputs/component-index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    Path("result.json").write_text(json.dumps(groups, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"components": len(groups), "feedback_groups": sum(c["classification"] != "ordinary_singleton" for c in classified)}))


def condense():
    _, edges, _, digest = graph_register()
    index = json.loads(Path("outputs/component-index.json").read_text(encoding="utf-8"))
    if index["source_sha256"] != digest:
        raise ValueError("Relation register changed: recalculate components")
    style = json.loads(Path("assets/diagram-style.json").read_text(encoding="utf-8"))
    if style["rankdir"] not in {"LR", "TB"}:
        raise ValueError("Diagram direction must be LR or TB")
    owner = {n: c["component_id"] for c in index["components"] for n in c["members"]}
    cross = sorted({(owner[u], owner[v]) for u, v in edges if owner[u] != owner[v]})
    dot = ["digraph feedback_review {", "  rankdir=" + style["rankdir"] + ";", "  node [shape=box style=filled];"]
    cards = []
    for group in index["components"]:
        feedback = group["classification"] != "ordinary_singleton"
        label = group["component_id"] + "\n" + ", ".join(group["members"])
        dot.append("  " + group["component_id"] + " [label=" + json.dumps(label) + " fillcolor=" + json.dumps(style["feedback_fill"] if feedback else style["ordinary_fill"]) + "];")
        internal = [(u, v) for u, v in edges if owner[u] == owner[v] == group["component_id"]]
        relations = "".join("<li>" + html.escape(u) + " → " + html.escape(v) + "</li>" for u, v in internal)
        decision = "Coordinate an internal feedback review; do not remove an edge without its owning team." if feedback else "No internal feedback relation; keep this node in the handoff diagram."
        cards.append("<section><h2>" + group["component_id"] + " — " + html.escape(group["classification"]) + "</h2><p>Members: " + html.escape(", ".join(group["members"])) + "</p><p>" + decision + "</p><ul>" + relations + "</ul></section>")
    for u, v in cross:
        dot.append("  " + u + " -> " + v + ";")
    Path("outputs/condensation.dot").write_text("\n".join(dot) + "\n}\n", encoding="utf-8")
    report = '<!doctype html><meta charset="utf-8"><title>Directed feedback review</title><h1>Directed feedback review</h1><p>Registered nodes: ' + str(index["node_count"]) + '; distinct relations: ' + str(index["relation_count"]) + '; repeated source relations: ' + str(index["duplicate_relation_count"]) + '</p>' + "".join(cards)
    Path("outputs/feedback-review.html").write_text(report + "\n", encoding="utf-8")
    print(json.dumps({"condensed_links": len(cross), "diagram": "outputs/condensation.dot"}))


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    if argv is None:
        components()
        condense()
        return
    parser = argparse.ArgumentParser(); parser.add_argument("operation", choices=["components", "condense"])
    {"components": components, "condense": condense}[_workflow_arguments(parser, argv, []).operation]()


if __name__ == "__main__":
    main()
