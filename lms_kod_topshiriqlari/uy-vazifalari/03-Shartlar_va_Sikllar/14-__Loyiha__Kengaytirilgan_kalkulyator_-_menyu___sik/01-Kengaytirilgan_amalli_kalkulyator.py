op = int(input())
best = None
while op != 0:
    a = int(input())
    b = int(input())
    valid = True
    if op == 1:
        r = a + b
    if op == 2:
        r = a - b
    if op == 3:
        r = a * b
    if op == 4:
        if b == 0:
            valid = False
        if b != 0:
            r = a // b
    if op == 5:
        r = a ** b
    if op == 6:
        if b == 0:
            valid = False
        if b != 0:
            r = a % b
    if op < 1 or op > 6:
        valid = False
    if valid:
        print(r)
        if best is None or r > best:
            best = r
    op = int(input())
print('Eng katta natija:', best)
        