n1 = int(input())
a = {}
for _ in range(n1):
    parts = input().split()
    a[parts[0]] = parts[1]
n2 = int(input())
b = {}
for _ in range(n2):
    parts = input().split()
    b[parts[0]] = parts[1]
with open('pbook14_a.txt', 'w') as f:
    for k, v in a.items():
        f.write(k + '=' + v + '\n')
with open('pbook14_b.txt', 'w') as f:
    for k, v in b.items():
        f.write(k + '=' + v + '\n')
merged = {}
for fn in ['pbook14_a.txt', 'pbook14_b.txt']:
    with open(fn) as f:
        for line in f:
            if '=' in line:
                k, v = line.strip().split('=', 1)
                merged[k] = v
for k in sorted(merged):
    print(k, merged[k])
