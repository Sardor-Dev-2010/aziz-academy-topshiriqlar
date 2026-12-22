import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c1.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
with open('c1.csv') as f:
    for row in csv.reader(f):
        print(row[0] + ' ' + row[1])
