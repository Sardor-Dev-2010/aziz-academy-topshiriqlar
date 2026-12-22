n = int(input())
contacts = []
for _ in range(n):
    parts = input().split()
    contacts.append((parts[0], parts[1]))
with open('pbook5.txt', 'w') as f:
    for k, v in contacts:
        f.write(k + '=' + v + '\n')
cnt = 0
with open('pbook5.txt') as f:
    for line in f:
        if '=' in line:
            cnt += 1
print(cnt)
