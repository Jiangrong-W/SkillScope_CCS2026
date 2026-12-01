import argparse
import csv
import hashlib
import html
import json
import math
from pathlib import Path
from statistics import median


def load_channel():
    with Path("staging/inputs/readings.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    policy = json.loads(Path("assets/channel-policy.json").read_text(encoding="utf-8"))
    if not rows:
        raise ValueError("Empty acquisition: no baseline can be established")
    if any(r["quality"] != "accepted" for r in rows):
        raise ValueError("Unqualified acquisition rows need source review")
    values = []
    for ordinal, row in enumerate(rows):
        if int(row["sequence"]) != ordinal:
            raise ValueError("Sequence must be contiguous and preserve acquisition order")
        value = float(row["reading"])
        if not math.isfinite(value):
            raise ValueError("Measurement must be finite")
        values.append(value)
    multiplier = float(policy["mad_multiplier"])
    if not math.isfinite(multiplier) or multiplier <= 0:
        raise ValueError("MAD multiplier must be positive and finite")
    if not isinstance(policy.get("unit"), str) or not policy["unit"]:
        raise ValueError("One declared channel unit is required")
    digest = hashlib.sha256(Path("staging/inputs/readings.csv").read_bytes() + b"\0" + Path("assets/channel-policy.json").read_bytes()).hexdigest()
    return rows, values, policy, digest


def profile():
    _, values, policy, digest = load_channel()
    center = median(values)
    mad = median([abs(x - center) for x in values])
    baseline = {"count": len(values), "median": center, "mad": mad,
                "distinct_readings": len(set(values)), "unit": policy["unit"],
                "regime": "stable_batch" if mad == 0 else "robust_spread",
                "mad_multiplier": policy["mad_multiplier"], "input_sha256": digest}
    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/baseline.json").write_text(json.dumps(baseline, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"count": len(values), "regime": baseline["regime"], "median": center, "mad": mad}))


def queue():
    rows, values, policy, digest = load_channel()
    baseline = json.loads(Path("outputs/baseline.json").read_text(encoding="utf-8"))
    if baseline["input_sha256"] != digest:
        raise ValueError("Input changed: re-profile this acquisition before issuing the queue")
    center, mad = baseline["median"], baseline["mad"]
    flagged, decisions = [], []
    for i, value in enumerate(values):
        departure = abs(value - center)
        score = None if mad == 0 else departure / mad
        needs_review = value != center if mad == 0 else score > float(policy["mad_multiplier"])
        if needs_review:
            flagged.append(i)
        reason = "departure_from_flat_baseline" if mad == 0 and needs_review else "mad_limit_exceeded" if needs_review else "within_channel_policy"
        decisions.append({"sequence": i, "reading": rows[i]["reading"], "unit": policy["unit"],
                          "absolute_deviation": departure, "mad_score": "" if score is None else score,
                          "decision": "inspect" if needs_review else "routine", "reason": reason})
    with Path("outputs/inspection-queue.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(decisions[0]))
        writer.writeheader()
        writer.writerows(decisions)
    body = "".join("<tr>" + "".join("<td>" + html.escape(str(row[k])) + "</td>" for k in ["sequence", "reading", "decision", "reason"]) + "</tr>" for row in decisions)
    rule = "Flag unequal values in a stable batch" if mad == 0 else "Flag absolute deviation / MAD strictly greater than " + str(policy["mad_multiplier"])
    report = '<!doctype html><meta charset="utf-8"><title>Channel inspection review</title><h1>Channel inspection review</h1>'
    report += '<p>Unit: ' + html.escape(policy["unit"]) + '; samples: ' + str(len(values)) + '; inspection queue: ' + str(len(flagged)) + '</p>'
    report += '<p>' + html.escape(rule) + '</p><table><thead><tr><th>Sequence</th><th>Reading</th><th>Decision</th><th>Reason</th></tr></thead><tbody>' + body + '</tbody></table>'
    Path("outputs/channel-review.html").write_text(report + "\n", encoding="utf-8")
    result = {"median": center, "mad": mad, "outlier_indices": flagged}
    Path("result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"inspection_count": len(flagged), "queue": "outputs/inspection-queue.csv"}))


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    if argv is None:
        profile()
        queue()
        return
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=["profile", "queue"])
    operation = _workflow_arguments(parser, argv, []).operation
    {"profile": profile, "queue": queue}[operation]()


if __name__ == "__main__":
    main()
