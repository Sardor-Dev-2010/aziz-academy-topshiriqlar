l1 = input()
l2 = input()
query = input()
with open('cfg12.txt', 'w') as f:
    f.write(l1 + '\n')
    f.write(l2 + '\n')
d = {}
with open('cfg12.txt') as f:
    for line in f:
        line = line.rstrip('\n')
        if '=' in line:
            k, v = line.split('=', 1)
            d[k] = v
print(d.get(query, 'NOTFOUND'))
