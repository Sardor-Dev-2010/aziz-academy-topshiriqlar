import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c9.csv', 'w', newline='') as f:
    w = csv.writer(f, delimiter=';')
    for r in rows:
        w.writerow(r)
mx = None
with open('c9.csv') as f:
    for row in csv.reader(f, delimiter=';'):
        v = int(row[1])
        mx = v if mx is None else max(mx, v)
print(mx)
