soz = input()
d = {}
for h in soz:
    d[h] = d.get(h, 0) + 1
mv = max(d.values())
for h in d:
    if d[h] == mv:
        print(h)
        break