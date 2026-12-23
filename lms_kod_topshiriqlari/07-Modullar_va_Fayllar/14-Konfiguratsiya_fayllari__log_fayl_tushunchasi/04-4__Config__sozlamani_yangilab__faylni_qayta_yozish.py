l1 = input()
l2 = input()
key = input()
newv = input()
d = {}
for l in [l1, l2]:
    k, v = l.split('=', 1)
    d[k] = v
d[key] = newv
with open('cfg4.txt', 'w') as f:
    for k in sorted(d):
        f.write(k + '=' + d[k] + '\n')
for k in sorted(d):
    print(k + '=' + d[k])
