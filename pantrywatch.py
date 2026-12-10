#!/usr/bin/env python3
"""pantrywatch - track expiry dates of food and medicines so nothing gets wasted."""
import argparse, json, os, sys
from datetime import date, timedelta

STORE = os.environ.get("PANTRYWATCH_FILE", os.path.expanduser("~/.pantrywatch.json"))

def load():
    if os.path.exists(STORE):
        with open(STORE, encoding="utf-8") as f:
            return json.load(f)
    return []

def save(items):
    with open(STORE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)

def days_left(item, today=None):
    return (date.fromisoformat(item["expires"]) - (today or date.today())).days

def expiring(items, within, today=None):
    return sorted((i for i in items if days_left(i, today) <= within), key=lambda i: i["expires"])

def label(d):
    if d < 0: return f"EXPIRED {-d}d ago"
    if d == 0: return "expires TODAY"
    return f"{d}d left"

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("add"); a.add_argument("name"); a.add_argument("expires", help="YYYY-MM-DD")
    a.add_argument("--qty", default="1")
    s.add_parser("list")
    e = s.add_parser("soon"); e.add_argument("--days", type=int, default=7)
    r = s.add_parser("remove"); r.add_argument("name")
    args = p.parse_args(argv)
    items = load()
    if args.cmd == "add":
        date.fromisoformat(args.expires)
        items.append({"name": args.name, "expires": args.expires, "qty": args.qty})
        save(items); print(f"Added {args.name} (expires {args.expires})")
    elif args.cmd == "remove":
        keep = [i for i in items if i["name"].lower() != args.name.lower()]
        save(keep); print(f"Removed {len(items) - len(keep)} item(s)")
    else:
        show = items if args.cmd == "list" else expiring(items, args.days)
        for i in sorted(show, key=lambda i: i["expires"]):
            print(f"{i['expires']}  {i['name']} x{i['qty']}  ({label(days_left(i))})")
        if not show: print("Nothing to show.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
