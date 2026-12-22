import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c4.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
total = 0
cnt = 0
with open('c4.csv') as f:
    for row in csv.reader(f):
        total += int(row[1])
        cnt += 1
print(f'{total / cnt:.2f}' if cnt else '0.00')
