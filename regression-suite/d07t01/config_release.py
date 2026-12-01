"""Compose an ordered deployment configuration with a reviewable change ledger."""
import argparse
import copy
import json
import re
from pathlib import Path

from primitive import solve


def load_object(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate configuration key {key!r} in {path}")
            result[key] = value
        return result
    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(value, dict):
        raise ValueError(f"Configuration layer must be an object: {path}")
    return value


def changes(previous, layer, owner, prefix=""):
    rows = []
    for key, value in layer.items():
        dotted = f"{prefix}.{key}" if prefix else key
        old = previous.get(key)
        if isinstance(value, dict):
            if key in previous and not isinstance(old, dict):
                rows.append({"path": dotted, "operation": "replace_type", "layer": owner})
            rows.extend(changes(old if isinstance(old, dict) else {}, value, owner, dotted))
        else:
            operation = "delete" if value is None else "replace_array" if isinstance(value, list) else "set"
            rows.append({"path": dotted, "operation": operation, "layer": owner,
                         "existed": key in previous, "value": copy.deepcopy(value)})
    return rows


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Validate the release plan without writing deliverables")
    args = _workflow_arguments(parser, argv, [])
    plan = json.loads(Path("staging/inputs/release-plan.json").read_text(encoding="utf-8"))
    if plan.get("strategy") != "ordered-null-delete-arrays-replace" or not isinstance(plan.get("layers"), list):
        raise ValueError("Unknown merge strategy or missing ordered layers")
    names = [entry.get("name") for entry in plan["layers"]]
    if len(names) != len(set(names)) or any(not isinstance(name, str) or not name for name in names):
        raise ValueError("Each layer needs a distinct nonempty deployment name")
    layers, ledger, previous = [], [], {}
    for entry in plan["layers"]:
        relative = Path(entry["path"])
        if relative.is_absolute() or ".." in relative.parts or relative.parts[:2] != ("inputs", "layers"):
            raise ValueError("Layer references must stay under inputs/layers")
        layer = load_object(relative)
        ledger.extend(changes(previous, layer, entry["name"]))
        layers.append(layer)
        previous = solve({"layers": layers})
    result = solve({"layers": layers})
    if args.dry_run:
        print(json.dumps({"valid": True, "layer_count": len(layers), "change_count": len(ledger)}))
        return
    Path("deliverables").mkdir(exist_ok=True)
    serialized = json.dumps(result, ensure_ascii=False, sort_keys=True)
    Path("result.json").write_text(serialized, encoding="utf-8")
    Path("deliverables/effective-config.json").write_text(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2)+"\n", encoding="utf-8")
    Path("deliverables/change-ledger.json").write_text(json.dumps(ledger, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    env = []
    warnings = []
    for key, value in result.items():
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key) and isinstance(value, (str, bool, int, float)):
            env.append(f"{key.upper()}={json.dumps(value, ensure_ascii=False)}")
        else:
            warnings.append(f"{key}: kept in JSON only; nested/array/invalid environment key")
    Path("deliverables/deploy.env").write_text("\n".join(env)+("\n" if env else ""), encoding="utf-8")
    summary = ["# Deployment configuration review", "", f"Ordered layers: {', '.join(names) or '(none)' }", "",
               "Null deletes an inherited key; arrays replace rather than append. Missing keys inherit.", "",
               "| Path | Decision | Winning layer |", "|---|---|---|"]
    summary.extend(f"| `{row['path']}` | {row['operation']} | {row['layer']} |" for row in ledger)
    summary += ["", "## Export decisions", *[f"- {warning}" for warning in warnings], "",
                "Review deletion and type replacement before deployment. This package never modifies a running service."]
    Path("deliverables/release-review.md").write_text("\n".join(summary)+"\n", encoding="utf-8")
    print(serialized)


if __name__ == "__main__":
    main()
