acc = 0
while True:
    ch = input().strip()
    if ch == '=':
        print(acc)
        break
    x = int(input())
    if ch == '+':
        acc += x
    elif ch == '-':
        acc -= x
    elif ch == '*':
        acc *= x
    elif ch == '/':
        if x != 0:
            acc = acc // x