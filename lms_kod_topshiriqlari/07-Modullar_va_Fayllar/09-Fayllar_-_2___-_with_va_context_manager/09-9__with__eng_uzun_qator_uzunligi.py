n = int(input())
lines = [input() for _ in range(n)]
with open('w9.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
mx = 0
with open('w9.txt') as f:
    for l in f:
        mx = max(mx, len(l.rstrip('\n')))
print(mx)
