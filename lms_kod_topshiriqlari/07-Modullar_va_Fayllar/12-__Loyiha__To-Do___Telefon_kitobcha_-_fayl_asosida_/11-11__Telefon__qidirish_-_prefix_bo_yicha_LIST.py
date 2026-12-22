n = int(input())
d = {}
for _ in range(n):
    parts = input().split()
    d[parts[0]] = parts[1]
prefix = input().strip()
with open('pbook11.txt', 'w') as f:
    for k, v in d.items():
        f.write(k + '=' + v + '\n')
d2 = {}
with open('pbook11.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d2[k] = v
for k in sorted(d2):
    if k.startswith(prefix):
        print(k, d2[k])
