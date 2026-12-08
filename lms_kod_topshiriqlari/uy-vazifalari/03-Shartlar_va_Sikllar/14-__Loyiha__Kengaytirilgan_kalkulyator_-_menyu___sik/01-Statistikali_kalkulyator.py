cnt = 0
total = 0
op = int(input())
while op != 0:
    a = int(input())
    b = int(input())
    valid = True
    if op == 1:
        r = a + b
    elif op == 2:
        r = a - b
    elif op == 3:
        r = a * b
    elif op == 4:
        if b == 0:
            valid = False
        if b != 0:
            r = a // b
    if op < 1 or op > 4:
        valid = False
    if valid:
        print(r)
        cnt += 1
        total += r
    op = int(input())
print("Amallar:", cnt)
print("Natijalar yig'indisi:", total)