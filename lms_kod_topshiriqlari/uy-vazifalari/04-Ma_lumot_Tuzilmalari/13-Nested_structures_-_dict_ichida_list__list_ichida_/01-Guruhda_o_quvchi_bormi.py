n = int(input())
groups = {}
for _ in range(n):
    parts = input().split()
    groups[parts[0]] = parts[1:]
q = input().split()
g = q[0]
name = q[1]
print('Ha' if name in groups[g] else 'Yoq')