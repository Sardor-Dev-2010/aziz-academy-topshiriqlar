name1, phone1 = input().split()
name2, phone2 = input().split()
query = input()
pbook = {name1: phone1}
with open('pbook4.txt', 'w') as f:
    f.write(name1 + '=' + phone1 + '\n')
pbook[name2] = phone2
with open('pbook4.txt', 'w') as f:
    for k, v in pbook.items():
        f.write(k + '=' + v + '\n')
d = {}
with open('pbook4.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d[k] = v
print(d.get(query, 'NOTFOUND'))
