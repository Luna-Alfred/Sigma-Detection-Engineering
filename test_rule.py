import json
from pathlib import Path

events_path = Path(__file__).parent / "sample_events.json"
events = json.loads(events_path.read_text(encoding="utf-8"))

print("SIGMA RULE TEST: Failed Remote Desktop Logon")
print("-" * 52)

matches = 0
for event in events:
    matched = event.get("EventID") == 4625 and str(event.get("LogonType")) == "10"
    if matched:
        matches += 1
    result = "MATCH" if matched else "NO MATCH"
    print(f"{event['name']:<25} {result}")

print("-" * 52)
print(f"Events tested: {len(events)}")
print(f"Matches: {matches}")
print(f"Non-matches: {len(events) - matches}")
print("\nExpected result: 1 match (failed RDP), 3 non-matches.")
