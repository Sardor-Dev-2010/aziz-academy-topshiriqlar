N = int(input())
rows = []
for _ in range(N):
    p = input().split()
    rows.append((-int(p[1]), p[0]))
rows.sort()
for neg, name in rows:
    print(name, -neg)