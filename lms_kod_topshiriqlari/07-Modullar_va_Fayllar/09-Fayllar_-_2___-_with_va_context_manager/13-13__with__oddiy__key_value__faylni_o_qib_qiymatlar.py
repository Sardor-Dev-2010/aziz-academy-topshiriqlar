n = int(input())
pairs = [input() for _ in range(n)]
with open('w13.txt', 'w') as f:
    for p in pairs:
        f.write(p + '\n')
total = 0
with open('w13.txt') as f:
    for l in f:
        l = l.strip()
        if not l:
            continue
        total += int(l.split('=')[1])
print(total)
