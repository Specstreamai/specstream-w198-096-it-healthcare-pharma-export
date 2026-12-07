#!/usr/bin/env python3
"""Keyless CLI for Italy Healthcare and Pharmaceutical Directory Datasets powered by SpecStream."""
import argparse, json, urllib.parse, urllib.request

DEFAULT_QUERY = 'italian healthcare pharma'
SEARCH_URL = "https://specstream.ai/v1/data/lists/search"

def search(query: str = DEFAULT_QUERY, limit: int = 5) -> dict:
    qs = urllib.parse.urlencode({"q": query, "limit": limit})
    with urllib.request.urlopen(f"{SEARCH_URL}?{qs}", timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

def main() -> int:
    ap = argparse.ArgumentParser(description="Query SpecStream live verified datasets keyless")
    ap.add_argument("--query", default=DEFAULT_QUERY)
    ap.add_argument("--limit", type=int, default=5)
    args = ap.parse_args()
    print(json.dumps(search(args.query, args.limit), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
