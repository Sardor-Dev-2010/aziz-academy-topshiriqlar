name1, phone1 = input().split()
name2, phone2 = input().split()
with open('pbook2.txt', 'w') as f:
    f.write(name1 + '=' + phone1 + '\n')
    f.write(name2 + '=' + phone2 + '\n')
d = {}
with open('pbook2.txt') as f:
    for line in f:
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d[k] = v
for k in sorted(d):
    print(k, d[k])
