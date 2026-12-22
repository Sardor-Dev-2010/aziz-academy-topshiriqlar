import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c13.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
groups = {}
with open('c13.csv') as f:
    for row in csv.reader(f):
        groups[row[0]] = groups.get(row[0], 0) + int(row[1])
for name in sorted(groups):
    print(name, groups[name])
