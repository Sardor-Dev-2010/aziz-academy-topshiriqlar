n = int(input())
lines = [input() for _ in range(n)]
with open('log9.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('log9.txt') as f:
    for l in f:
        if l.startswith('ERROR:'):
            print(l.split(':', 1)[1].strip())
