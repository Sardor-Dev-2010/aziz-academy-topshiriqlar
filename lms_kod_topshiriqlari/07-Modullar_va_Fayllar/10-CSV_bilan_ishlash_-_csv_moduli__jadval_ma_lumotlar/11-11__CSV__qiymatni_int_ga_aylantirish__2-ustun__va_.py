import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c11.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
total = 0
with open('c11.csv') as f:
    for row in csv.reader(f):
        total += int(row[1])
print(total)
