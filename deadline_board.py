#!/usr/bin/env python3
"""deadline-board: aggregate deadlines from many sources into one sorted list.

Dashboards display; they do not aggregate or remind. This tool takes deadline
records from any source (JSON files, board exports, mail extraction) and
merges them into one urgency-sorted feed an assistant can read in one call,
instead of opening every board and stitching by hand.

Record shape: {"title": str, "deadline": "2026-12-19T18:00:00+08:00",
               "source": str, "id": optional str, "note": optional str}
No business data ships with the tool; sources stay local to each user.
"""
import json, sys
from datetime import datetime, timezone

def parse_time(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def aggregate(records, now=None):
    now = now or datetime.now(timezone.utc)
    out = []
    for r in records:
        try:
            dl = parse_time(r["deadline"])
        except Exception:
            continue
        hours = (dl - now).total_seconds() / 3600
        out.append({**r, "hours_left": round(hours, 1),
                    "urgency": "overdue" if hours < 0 else "critical" if hours < 6
                               else "soon" if hours < 48 else "later"})
    return sorted(out, key=lambda x: x["hours_left"])

def due_within(records, hours, now=None):
    return [r for r in aggregate(records, now) if r["hours_left"] <= hours]

if __name__ == "__main__":
    records = []
    for path in sys.argv[1:]:
        data = json.loads(open(path).read())
        records.extend(data if isinstance(data, list) else data.get("deadlines", []))
    print(json.dumps(aggregate(records), ensure_ascii=False, indent=2))
