cmd = input().strip()
a = input()
b = input()
try:
    x = int(a)
    y = int(b)
except ValueError:
    print('BAD')
else:
    if cmd == 'ADD':
        print(x + y)
    elif cmd == 'DIV':
        print('DIV0' if y == 0 else x // y)
    else:
        print('BAD')
