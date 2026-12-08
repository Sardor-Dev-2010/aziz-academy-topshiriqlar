R = int(input())
total = 0
best = None
for i in range(1, R + 1):
    secret = int(input())
    tries = 0
    while True:
        g = int(input())
        tries += 1
        if g == secret:
            break
    print('Round %d: %d urinish' % (i, tries))
    total += tries
    if best is None or tries < best:
        best = tries
print('Jami:', total)
print('Eng yaxshi:', best)