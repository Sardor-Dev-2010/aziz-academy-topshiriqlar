op = input().strip()
a = input()
b = input()
try:
    x = float(a)
    y = float(b)
    if op == 'ADD':
        print(f'{x + y:.2f}')
    elif op == 'SUB':
        print(f'{x - y:.2f}')
    elif op == 'MUL':
        print(f'{x * y:.2f}')
    elif op == 'DIV':
        print(f'{x / y:.2f}')
    else:
        print('OPERR')
except ValueError:
    print('BAD')
except ZeroDivisionError:
    print('DIV0')
