n = int(input())
lines = [input() for _ in range(n)]
with open('cfg3.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
total = 0
with open('cfg3.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            total += int(v)
print(total)
