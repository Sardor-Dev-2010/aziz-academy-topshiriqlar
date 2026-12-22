n = int(input())
lines = [input() for _ in range(n)]
with open('task14.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
out = []
with open('task14.txt') as f:
    for line in f:
        line = line.rstrip('\n')
        if line.strip() != '':
            out.append(line)
print('\n'.join(out))
