import json
d = json.loads(input())
best_key = None
best_val = None
for k in sorted(d):
    v = d[k]
    if best_val is None or v > best_val:
        best_val = v
        best_key = k
print(best_key)
