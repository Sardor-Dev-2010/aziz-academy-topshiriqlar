n = int(input())
votes = {}
for _ in range(n):
    v = input().strip()
    if v not in votes:
        votes[v] = 0
    votes[v] += 1
best = None
bestc = -1
for k in votes:
    if votes[k] > bestc:
        bestc = votes[k]
        best = k
print(best)