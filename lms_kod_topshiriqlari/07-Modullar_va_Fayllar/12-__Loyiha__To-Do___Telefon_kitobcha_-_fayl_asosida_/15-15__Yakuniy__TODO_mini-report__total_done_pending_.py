import json
n = int(input())
items = []
for _ in range(n):
    line = input()
    title, done = line.rsplit(' ', 1)
    items.append({"title": title, "done": done == '1'})
with open('todo15.json', 'w') as f:
    json.dump(items, f, ensure_ascii=False)
with open('todo15.json') as f:
    data = json.load(f)
total = len(data)
done_count = sum(1 for t in data if t['done'])
pending = total - done_count
print(f'total {total}')
print(f'done {done_count}')
print(f'pending {pending}')
