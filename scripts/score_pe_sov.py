#!/usr/bin/env python3
import json, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
runs = data["totals"]["runs"]
print(f"Dataset: {data['dataset']} ({data['version']}) | runs={runs} | firms={data['totals']['unique_firms_mentioned']}")
for row in data["top_firms_mentioned"][:15]:
    print(f"  #{row['rank']:2d} {row['firm']:28} {row['mentions']:2d}/{runs} ({100*row['mentions']/runs:4.1f}%)")
