"""
Check class_names.json stats.
"""
import json
from collections import defaultdict

with open(r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app\class_names.json", encoding='utf-8') as f:
    data = json.load(f)

print(f"Total classes: {len(data)}")
print(f"Keys range: {min(int(k) for k in data.keys())} to {max(int(k) for k in data.keys())}")

crops = defaultdict(list)
for k, v in data.items():
    crop = v.split('___')[0]
    crops[crop].append(k)

print(f"\nTotal unique crops: {len(crops)}")
for crop, ids in sorted(crops.items()):
    print(f"  {crop}: {len(ids)} classes (ids: {sorted([int(x) for x in ids])})")
