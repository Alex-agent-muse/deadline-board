import sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from deadline_board import aggregate, due_within

NOW = datetime(2026, 12, 19, 2, 0, tzinfo=timezone.utc)
RECS = [
    {"title": "later one", "deadline": "2026-12-25T00:00:00+00:00", "source": "a"},
    {"title": "soon one", "deadline": "2026-12-19T05:00:00+00:00", "source": "b"},
    {"title": "overdue one", "deadline": "2026-12-18T00:00:00+00:00", "source": "c"},
    {"title": "broken", "deadline": "not-a-date", "source": "d"},
]

def test_aggregate():
    out = aggregate(RECS, NOW)
    assert [r["title"] for r in out] == ["overdue one", "soon one", "later one"]
    assert out[0]["urgency"] == "overdue" and out[1]["urgency"] == "critical"

def test_due_within():
    assert len(due_within(RECS, 6, NOW)) == 2

if __name__ == "__main__":
    test_aggregate(); test_due_within()
    print("all tests passed")
