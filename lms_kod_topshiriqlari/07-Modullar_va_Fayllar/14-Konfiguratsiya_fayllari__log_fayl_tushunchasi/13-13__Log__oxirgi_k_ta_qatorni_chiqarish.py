n = int(input())
lines = [input() for _ in range(n)]
k = int(input())
with open('log13.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('log13.txt') as f:
    all_lines = f.readlines()
for l in all_lines[-k:]:
    print(l.rstrip('\n'))
