import json
n = int(input())
items = []
for _ in range(n):
    parts = input().rsplit(' ', 1)
    items.append({"title": parts[0], "done": parts[1] == '1'})
with open('todo8.json', 'w') as f:
    json.dump(items, f, ensure_ascii=False)
with open('todo8.json') as f:
    data = json.load(f)
print(sum(1 for t in data if t['done']))
