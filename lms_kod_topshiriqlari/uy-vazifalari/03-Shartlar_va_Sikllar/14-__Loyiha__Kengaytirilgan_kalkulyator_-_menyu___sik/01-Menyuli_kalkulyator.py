op = int(input())
while op != 0:
    a = int(input())
    b = int(input())
    if op == 1:
        print(a + b)
    elif op == 2:
        print(a - b)
    elif op == 3:
        print(a * b)
    elif op == 4:
        if b == 0:
            print("Xato")
        if b != 0:
            print(a // b)
    if op < 1 or op > 4:
        print("Noma'lum")
    op = int(input())