n = int(input())
lines = [input() for _ in range(n)]
with open('cfg11.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
d = {}
with open('cfg11.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d[k] = v
for k in sorted(d):
    print(k)
