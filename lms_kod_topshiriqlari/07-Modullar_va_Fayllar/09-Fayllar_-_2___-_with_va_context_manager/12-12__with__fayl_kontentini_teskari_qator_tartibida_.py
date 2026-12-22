n = int(input())
lines = [input() for _ in range(n)]
with open('w12.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('w12.txt') as f:
    data = [l.rstrip('\n') for l in f]
for l in reversed(data):
    print(l)
