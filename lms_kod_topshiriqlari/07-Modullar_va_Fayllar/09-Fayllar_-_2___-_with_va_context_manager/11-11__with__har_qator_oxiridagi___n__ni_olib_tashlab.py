n = int(input())
lines = [input() for _ in range(n)]
with open('w11.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('w11.txt') as f:
    for l in f:
        print(l.rstrip('\n'))
