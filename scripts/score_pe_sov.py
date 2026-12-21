#!/usr/bin/env python3
"""Print the ranking of a dataset release and, for v1.1+, recompute it from the per-answer firm lists.

Usage: python3 scripts/score_pe_sov.py dataset/pe-ai-partners-2026-12-21.json
"""
import json
import sys
from collections import Counter

data = json.load(open(sys.argv[1], encoding="utf-8"))
totals = data["totals"]
n = totals.get("answers", totals.get("runs"))
print(f"Dataset: {data['dataset']} ({data['version']}) | answers={n} | firms={totals['unique_firms_mentioned']}")
for row in data["top_firms_mentioned"][:15]:
    print(f"  #{row['rank']:2d} {row['firm']:28} {row['mentions']:2d}/{n} ({100 * row['mentions'] / n:4.1f}%)")

answers = data.get("answers")
if answers:
    excluded = data.get("publisher_disclosure", {}).get("firm")
    counts = Counter(f["canonical"] for a in answers for f in a["firms"] if f["canonical"] != excluded)
    published = {r["canonical"]: r["mentions"] for r in data["top_firms_mentioned"]}
    mismatches = {c: (counts.get(c, 0), m) for c, m in published.items() if counts.get(c, 0) != m}
    extra = set(counts) - set(published)
    if mismatches or extra or len(answers) != n:
        print(f"CHECK FAILED: mismatches={mismatches} extra={sorted(extra)} answers={len(answers)}")
        sys.exit(1)
    print(f"Check: ranking recomputed from {len(answers)} answers matches all {len(published)} firms.")
