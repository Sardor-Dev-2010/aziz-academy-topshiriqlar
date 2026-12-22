import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c10.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
with open('c10.csv') as f:
    for row in csv.reader(f):
        print(row)
