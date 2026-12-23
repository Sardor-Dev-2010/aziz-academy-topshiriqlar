n = int(input())
lines = [input() for _ in range(n)]
with open('enc8.txt', 'w', encoding='utf-8') as f:
    for l in lines:
        f.write(l + '\n')
cnt = 0
with open('enc8.txt', 'r', encoding='utf-8') as f:
    for line in f:
        cnt += 1
print(cnt)
