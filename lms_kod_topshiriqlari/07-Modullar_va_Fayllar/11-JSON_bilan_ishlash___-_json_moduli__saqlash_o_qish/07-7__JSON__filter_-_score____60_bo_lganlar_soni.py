import json
n = int(input())
items = []
for _ in range(n):
    parts = input().split()
    items.append({"name": parts[0], "score": int(parts[1])})
text = json.dumps(items)
data = json.loads(text)
print(sum(1 for x in data if x['score'] >= 60))
