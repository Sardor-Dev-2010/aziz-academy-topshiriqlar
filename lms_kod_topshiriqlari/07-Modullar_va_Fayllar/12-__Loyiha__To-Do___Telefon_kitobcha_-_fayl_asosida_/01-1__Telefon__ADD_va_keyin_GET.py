name = input()
phone = input()
query = input()
pbook = {}
try:
    with open('pbook1.txt') as f:
        for line in f:
            if '=' in line:
                k, v = line.strip().split('=', 1)
                pbook[k] = v
except FileNotFoundError:
    pass
pbook[name] = phone
with open('pbook1.txt', 'w') as f:
    for k in pbook:
        f.write(k + '=' + pbook[k] + '\n')
d = {}
with open('pbook1.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d[k] = v
print(d.get(query, 'NOTFOUND'))
