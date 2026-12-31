import json
n = int(input())
items = []
for _ in range(n):
    parts = input().split()
    items.append({"name": parts[0], "score": int(parts[1])})
data = json.loads(json.dumps(items))
best = None
best_score = None
for x in data:
    if best_score is None or x['score'] > best_score:
        best_score = x['score']
        best = x['name']
print(best)
