import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "data" / "security_events.csv"
OUTPUT = ROOT / "deliverables" / "triage_summary.txt"

def load_events():
    with EVENTS.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def failed_logons_by_user(events):
    counts = Counter()
    for event in events:
        if event["event_type"] == "AUTH" and event["action"] == "FAILURE":
            counts[(event["username"], event["source_ip"])] += 1
    return counts

def main():
    events = load_events()
    counts = failed_logons_by_user(events)
    suspicious = [(key, count) for key, count in counts.items() if count >= 3]
    high = [e for e in events if e["severity"] in ("high", "critical")]
    OUTPUT.parent.mkdir(exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as f:
        f.write(f"Events analysed: {len(events)}\n")
        f.write(f"High/critical events: {len(high)}\n")
        f.write("Users/source IPs with 3+ failed logons:\n")
        for (user, ip), count in suspicious:
            f.write(f"- {user} from {ip}: {count} failures\n")
    print(OUTPUT.read_text(encoding="utf-8"))

if __name__ == "__main__":
    main()
