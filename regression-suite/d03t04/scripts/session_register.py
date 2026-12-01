import argparse
import csv
import hashlib
import html
import json
from datetime import datetime, timezone
from pathlib import Path


def load_events():
    with Path("staging/inputs/event-stream.csv").open(encoding="utf-8", newline="") as handle:
        source = list(csv.DictReader(handle))
    clock = json.loads(Path("assets/session-clock.json").read_text(encoding="utf-8"))
    origin = datetime.fromisoformat(clock["origin_utc"])
    if origin.tzinfo is None or not isinstance(clock["gap_seconds"], int) or clock["gap_seconds"] < 0:
        raise ValueError("Explicit timezone origin and a nonnegative whole-second gap are required")
    seen, records = set(), []
    for position, row in enumerate(source):
        if not row["event_id"] or row["event_id"] in seen:
            raise ValueError("Duplicate or empty event identity")
        seen.add(row["event_id"])
        instant = datetime.fromisoformat(row["event_time"])
        if instant.tzinfo is None:
            raise ValueError("Naive timestamps cannot enter a UTC session register")
        offset = (instant - origin).total_seconds()
        if offset != int(offset):
            raise ValueError("Session register requires whole-second timestamps")
        records.append({"event_id": row["event_id"], "ingestion_position": position,
                        "relative_seconds": int(offset), "event_time_utc": instant.astimezone(timezone.utc).isoformat()})
    digest = hashlib.sha256(Path("staging/inputs/event-stream.csv").read_bytes() + b"\0" + Path("assets/session-clock.json").read_bytes()).hexdigest()
    return records, clock, digest


def index_events():
    records, clock, digest = load_events()
    ordered = sorted(records, key=lambda r: (r["relative_seconds"], r["ingestion_position"]))
    Path("outputs").mkdir(exist_ok=True)
    with Path("outputs/ordered-events.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["event_id", "ingestion_position", "relative_seconds", "event_time_utc"])
        writer.writeheader(); writer.writerows(ordered)
    audit = {"event_count": len(ordered), "reordered": [r["event_id"] for r in ordered] != [r["event_id"] for r in records],
             "duplicate_timestamp_count": len(records) - len({r["relative_seconds"] for r in records}),
             "origin_utc": clock["origin_utc"], "gap_seconds": clock["gap_seconds"], "source_sha256": digest}
    Path("outputs/clock-audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit))


def register_sessions():
    _, clock, digest = load_events()
    audit = json.loads(Path("outputs/clock-audit.json").read_text(encoding="utf-8"))
    if audit["source_sha256"] != digest:
        raise ValueError("Source or clock changed: rebuild chronological index")
    with Path("outputs/ordered-events.csv").open(encoding="utf-8", newline="") as handle:
        ordered = list(csv.DictReader(handle))
    sessions, assignments = [], []
    previous = None
    for row in ordered:
        instant = int(row["relative_seconds"])
        if previous is None or instant - previous > clock["gap_seconds"]:
            sessions.append({"session_id": "S" + str(len(sessions) + 1).zfill(3), "start": instant, "end": instant,
                             "count": 0, "idle_before_seconds": "" if previous is None else instant - previous})
        current = sessions[-1]; current["end"] = instant; current["count"] += 1
        assignments.append({"event_id": row["event_id"], "session_id": current["session_id"],
                            "relative_seconds": instant, "event_time_utc": row["event_time_utc"]})
        previous = instant
    with Path("outputs/session-register.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["session_id", "start", "end", "duration_seconds", "count", "idle_before_seconds"])
        writer.writeheader()
        for session in sessions:
            writer.writerow(dict(session, duration_seconds=session["end"] - session["start"]))
    with Path("outputs/event-membership.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["event_id", "session_id", "relative_seconds", "event_time_utc"])
        writer.writeheader(); writer.writerows(assignments)
    result = [{k: s[k] for k in ["start", "end", "count"]} for s in sessions]
    Path("result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    width, height = 840, max(120, 60 + len(sessions) * 48)
    lo = sessions[0]["start"] if sessions else 0
    span = max(1, sessions[-1]["end"] - lo) if sessions else 1
    drawing = ['<svg xmlns="http://www.w3.org/2000/svg" width="' + str(width) + '" height="' + str(height) + '" role="img"><title>Activity sessions</title>', '<text x="15" y="24">Activity sessions; relative seconds from ' + html.escape(clock["origin_utc"]) + '</text>']
    if not sessions:
        drawing.append('<text x="15" y="70">No events received</text>')
    for i, s in enumerate(sessions):
        y = 60 + i * 48; x1 = 120 + 680 * (s["start"] - lo) / span; x2 = 120 + 680 * (s["end"] - lo) / span
        drawing.append('<text x="15" y="' + str(y + 4) + '">' + s["session_id"] + ' (' + str(s["count"]) + ' events)</text>')
        drawing.append('<line x1="' + str(x1) + '" x2="' + str(x2) + '" y1="' + str(y) + '" y2="' + str(y) + '" stroke="#176b87" stroke-width="6"/><circle cx="' + str(x1) + '" cy="' + str(y) + '" r="4" fill="#176b87"/>')
        drawing.append('<text x="' + str(x1) + '" y="' + str(y + 20) + '">' + str(s["start"]) + ' → ' + str(s["end"]) + '</text>')
    Path("outputs/activity-timeline.svg").write_text("\n".join(drawing) + '</svg>\n', encoding="utf-8")
    print(json.dumps({"sessions": len(sessions), "assigned_events": len(assignments)}))


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    if argv is None:
        index_events()
        register_sessions()
        return
    parser = argparse.ArgumentParser(); parser.add_argument("operation", choices=["index", "sessions"])
    {"index": index_events, "sessions": register_sessions}[_workflow_arguments(parser, argv, []).operation]()


if __name__ == "__main__":
    main()
