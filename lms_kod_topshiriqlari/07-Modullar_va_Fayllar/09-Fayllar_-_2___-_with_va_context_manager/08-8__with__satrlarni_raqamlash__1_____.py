n = int(input())
lines = [input() for _ in range(n)]
with open('w8.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('w8.txt') as f:
    k = 1
    for l in f:
        l = l.rstrip('\n')
        print(str(k) + ') ' + l)
        k += 1
