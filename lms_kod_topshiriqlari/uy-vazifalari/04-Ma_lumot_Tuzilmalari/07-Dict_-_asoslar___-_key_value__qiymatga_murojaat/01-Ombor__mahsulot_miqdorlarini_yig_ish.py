n = int(input())
d = {}
order = []
for _ in range(n):
    p = input().split()
    name = p[0]
    qty = int(p[1])
    if name not in d:
        d[name] = 0
        order.append(name)
    d[name] += qty
for name in order:
    print(name, d[name])