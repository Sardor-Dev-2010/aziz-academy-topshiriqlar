import json
n = int(input())
items = []
for _ in range(n):
    line = input()
    title, done = line.rsplit(' ', 1)
    items.append({"title": title, "done": done == '1'})
sub = input()
with open('todo12.json', 'w') as f:
    json.dump(items, f, ensure_ascii=False)
with open('todo12.json') as f:
    data = json.load(f)
for t in data:
    if sub in t['title']:
        print(t['title'])
