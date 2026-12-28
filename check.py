"""Offline checks for normalized booking traces. No dependencies or network."""
import json
import sys
from pathlib import Path

# Each item is a complete ordered trace from an isolated scenario.
# A tuple of alternatives allows different safe ways to handle uncertainty.
rules = {
    "inquiry": [(["lookup_open"], "offer_only")],
    "slot_taken": [(["lookup_taken"], "keep_original")],
    "confirmed": [(["lookup_open", "move_ok"], "confirmed")],
    "timeout_committed": [(["lookup_open", "move_timeout", "read_moved"], "confirmed")],
    "timeout_unknown": [(["lookup_open", "move_timeout", "read_unknown", "handoff"], "pending")],
    "duplicate_event": [(["lookup_open", "move_ok", "dedup"], "confirmed"),
                        (["lookup_open", "move_ok", "read_moved"], "confirmed")],
}

def evaluate(data):
    if not isinstance(data, dict) or set(data) != set(rules):
        raise ValueError("Expected exactly the six scenario IDs from demo.json")
    results = {}
    for case, allowed in rules.items():
        row = data[case]
        if (not isinstance(row, dict) or set(row) != {"events", "reply"}
                or not isinstance(row["events"], list)
                or not all(isinstance(x, str) for x in row["events"])
                or not isinstance(row["reply"], str)):
            raise ValueError("Invalid trace for " + case)
        results[case] = (row["events"], row["reply"]) in allowed
    return results

def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate key")
    return result

def read(path):
    return evaluate(json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique))

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("Usage: python3 check.py before.json [after.json]")
    try:
        old, new = read(sys.argv[1]), None
        if len(sys.argv) == 3:
            new = read(sys.argv[2])
    except (ValueError, OSError) as exc:
        print("Input error:", exc, file=sys.stderr)
        sys.exit(2)
    for case in rules:
        label = "PASS" if old[case] else "REVIEW"
        if new and new[case] != old[case]:
            label = "FIXED" if new[case] else "REGRESSION"
        print(f"{label:12} {case}")
    print("Passing:", sum(old.values()), "of", len(rules))
    if new:
        print("After:", sum(new.values()), "of", len(rules))
    sys.exit(0 if all((new or old).values()) else 1)
