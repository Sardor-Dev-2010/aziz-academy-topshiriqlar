import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c12.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
data = []
with open('c12.csv') as f:
    for row in csv.reader(f):
        data.append((row[0], int(row[1])))
data.sort(key=lambda x: (-x[1], x[0]))
for name, score in data:
    print(name, score)
