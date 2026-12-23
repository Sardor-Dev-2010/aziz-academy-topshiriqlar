n = int(input())
lines = [input() for _ in range(n)]
with open('log7.txt', 'w') as f:
    pass
with open('log7.txt', 'a') as f:
    for l in lines:
        f.write('INFO: ' + l + '\n')
with open('log7.txt') as f:
    print(len(f.readlines()))
