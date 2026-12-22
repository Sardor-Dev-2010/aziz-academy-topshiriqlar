import csv
n = int(input())
rows = [input().split() for _ in range(n)]
with open('c3.csv', 'w', newline='') as f:
    w = csv.writer(f)
    for r in rows:
        w.writerow(r)
best_name = None
best_score = None
with open('c3.csv') as f:
    for row in csv.reader(f):
        sc = int(row[1])
        if best_score is None or sc > best_score:
            best_score = sc
            best_name = row[0]
print(best_name, best_score)
