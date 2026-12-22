contacts = {}
for _ in range(3):
    parts = input().split()
    contacts[parts[0]] = parts[1]
to_del = input().strip()
with open('pbook3.txt', 'w') as f:
    for k, v in contacts.items():
        f.write(k + '=' + v + '\n')
d = {}
with open('pbook3.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d[k] = v
if to_del in d:
    del d[to_del]
for k in sorted(d):
    print(k, d[k])
