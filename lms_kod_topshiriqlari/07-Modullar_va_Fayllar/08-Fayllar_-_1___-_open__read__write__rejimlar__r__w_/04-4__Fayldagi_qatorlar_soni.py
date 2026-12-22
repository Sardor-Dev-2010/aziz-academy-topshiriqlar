n = int(input())
lines = []
for _ in range(n):
    lines.append(input())

with open('task4.txt', 'w') as f:
    for line in lines:
        f.write(line + '\n')

with open('task4.txt', 'r') as f:
    print(len(f.readlines()))
