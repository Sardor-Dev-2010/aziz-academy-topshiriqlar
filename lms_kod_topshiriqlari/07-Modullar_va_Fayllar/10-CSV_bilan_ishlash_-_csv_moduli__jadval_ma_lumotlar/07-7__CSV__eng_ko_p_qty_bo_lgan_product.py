import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c7.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
best = None
best_qty = None
with open('c7.csv') as f:
    for row in csv.reader(f):
        q = int(row[1])
        if best_qty is None or q > best_qty:
            best_qty = q
            best = row[0]
print(best)
