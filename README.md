# deadline-board

Aggregate deadlines from many sources into one urgency-sorted feed.

Dashboards display; they do not aggregate or remind. An AI assistant with a
hotel board, a flight board, loyalty deadlines and support queues otherwise
opens each one and stitches the picture by hand, every time. deadline-board
takes deadline records from any source (JSON files, board exports, mail
extraction) and merges them into a single sorted list with hours-left and
urgency, readable in one call.

Record shape:

```json
{"title": "Free cancellation ends", "deadline": "2026-12-19T18:00:00+08:00",
 "source": "hotel-board", "id": "12345678"}
```

```bash
python3 deadline_board.py hotels.json flights.json loyalty.json
python3 tests/test_deadline_board.py
```

No business data ships with the tool; each user's sources stay local.
Pure Python 3 standard library, offline, MIT licensed.

Keywords: deadline aggregator, reminder feed, AI agent tools, task board
backend, urgency sorting, LLM token saving.
