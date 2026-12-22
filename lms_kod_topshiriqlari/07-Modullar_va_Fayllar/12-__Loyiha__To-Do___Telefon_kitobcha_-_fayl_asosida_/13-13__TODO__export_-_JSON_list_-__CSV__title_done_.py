import csv
import json
n = int(input())
items = []
for _ in range(n):
    line = input()
    title, done = line.rsplit(' ', 1)
    items.append({"title": title, "done": done == '1'})
with open('todo13.json', 'w') as f:
    json.dump(items, f, ensure_ascii=False)
with open('todo13.json') as f:
    data = json.load(f)
with open('todo13.csv', 'w', newline='') as f:
    w = csv.writer(f, delimiter=',')
    for t in data:
        w.writerow([t['title'], 1 if t['done'] else 0])
cnt = 0
with open('todo13.csv') as f:
    for row in csv.reader(f):
        if row[1] == '1':
            cnt += 1
print(cnt)
