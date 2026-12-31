import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c15.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
scores = []
with open('c15.csv') as f:
    for row in csv.reader(f):
        scores.append(int(row[1]))
print(len(scores))
print(sum(scores))
print(f'{sum(scores) / len(scores):.2f}' if scores else '0.00')
print(max(scores) if scores else 0)
