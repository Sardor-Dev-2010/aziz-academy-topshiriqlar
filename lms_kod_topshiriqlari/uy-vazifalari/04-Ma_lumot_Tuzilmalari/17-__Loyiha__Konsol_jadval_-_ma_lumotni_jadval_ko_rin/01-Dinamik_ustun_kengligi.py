N = int(input())
names = []
for _ in range(N):
    names.append(input().strip())
w = 0
for x in names:
    if len(x) > w:
        w = len(x)
for x in names:
    print(x.ljust(w) + '|')