a = input()
b = input()
try:
    x = float(a)
    y = float(b)
    print(f'{x / y:.2f}')
except ValueError:
    print('BAD')
except ZeroDivisionError:
    print('DIV0')
