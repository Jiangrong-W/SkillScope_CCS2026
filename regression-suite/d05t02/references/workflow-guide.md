---
name: directed-cycle-review
description: Identify directed feedback groups from an edge register, distinguish singleton/self-loop groups, and hand off a condensed dependency diagram for review.
---
# Directed feedback review

Use this to review a directed service or relation graph before a team changes its connections. A strongly connected group means every member can reach every other member; it does not imply that every edge is redundant. The workflow recommends which groups require joint review, not which production edge to delete.

Supply `inputs/node-register.csv` with unique `node_id` values and `inputs/directed-links.csv` with `from_node,to_node`. Every endpoint must exist in the register. An empty link file is valid. Duplicate links are counted in the input audit and normalized to one relation for the graph algorithms. Diagram conventions live in `assets/diagram-style.json`; classification rules are in `references/feedback-review.md`.

1. Run the execution sequence below. It audits endpoints and duplicate links, partitions the graph with a directed low-link traversal, and writes `outputs/node-components.csv`, `outputs/component-index.json` and `result.json`. An undeclared endpoint stops the review rather than silently creating a service.
2. Read the component membership. Groups with two or more members require coordinated review. A singleton requires review only when the original link register includes its self-loop. Isolated and ordinary singleton groups should remain visible without a cycle alarm.
3. Run the execution sequence below. This requires unchanged input files, reduces cross-group relations to unique component links, and writes `outputs/condensation.dot` and `outputs/feedback-review.html`. Internal relations are listed in the HTML with their member groups; cross-group relations appear in the DOT. Do not remove arbitrary links just to make the diagram look acyclic.

Deliver the node/component CSV, component index, DOT and HTML review plus `result.json`. DOT is a standard Graphviz file; rendering it is optional and needs no external diagram API. The HTML can be read locally even without Graphviz.
