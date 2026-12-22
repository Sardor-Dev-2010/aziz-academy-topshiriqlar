n = int(input())
lines = [input() for _ in range(n)]
with open('w4.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('w4.txt') as f:
    print(len(f.readlines()))
