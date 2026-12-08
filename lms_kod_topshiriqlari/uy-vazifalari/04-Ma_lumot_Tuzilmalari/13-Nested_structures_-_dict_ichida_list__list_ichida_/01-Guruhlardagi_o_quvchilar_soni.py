n = int(input())
groups = {}
for _ in range(n):
    parts = input().split()
    groups[parts[0]] = parts[1:]
for g in groups:
    print(g, len(groups[g]))