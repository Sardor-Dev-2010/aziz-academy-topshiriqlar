import json
n = int(input())
d = {}
for _ in range(n):
    parts = input().split()
    d[parts[0]] = parts[1]
with open('pbook10.txt', 'w') as f:
    for k, v in d.items():
        f.write(k + '=' + v + '\n')
d2 = {}
with open('pbook10.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d2[k] = v
with open('pbook10.json', 'w') as f:
    json.dump(d2, f, sort_keys=True, ensure_ascii=False)
with open('pbook10.json') as f:
    data = json.load(f)
print(len(data))
