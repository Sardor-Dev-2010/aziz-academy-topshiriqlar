op = input().strip()
a = input()
b = input()
try:
    x = float(a)
    y = float(b)
    if op == 'ADD':
        r = x + y
    elif op == 'SUB':
        r = x - y
    elif op == 'MUL':
        r = x * y
    elif op == 'DIV':
        r = x / y
    else:
        print('OPERR')
        raise SystemExit
    print(f'{r:.2f}')
except ValueError:
    print('BAD')
except ZeroDivisionError:
    print('DIV0')
