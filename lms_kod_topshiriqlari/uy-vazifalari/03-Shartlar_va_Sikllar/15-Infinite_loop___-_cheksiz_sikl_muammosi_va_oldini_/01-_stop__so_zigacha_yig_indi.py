s = 0
while True:
    t = input().strip()
    if t == 'stop':
        break
    s += int(t)
print(s)