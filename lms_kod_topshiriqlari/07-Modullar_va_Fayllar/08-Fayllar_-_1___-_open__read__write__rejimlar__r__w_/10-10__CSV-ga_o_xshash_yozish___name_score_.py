n = int(input())
rows = []
for _ in range(n):
    parts = input().split()
    rows.append(parts[0] + ',' + parts[1])
with open('task10.txt', 'w') as f:
    for r in rows:
        f.write(r + '\n')
with open('task10.txt') as f:
    content = f.read()
print(content.rstrip('\n'))
