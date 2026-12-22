n = int(input())
lines = [input() for _ in range(n)]
with open('task13.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
best = ''
first = True
with open('task13.txt') as f:
    for line in f:
        line = line.rstrip('\n')
        if first or len(line) > len(best):
            best = line
            first = False
print(best)
