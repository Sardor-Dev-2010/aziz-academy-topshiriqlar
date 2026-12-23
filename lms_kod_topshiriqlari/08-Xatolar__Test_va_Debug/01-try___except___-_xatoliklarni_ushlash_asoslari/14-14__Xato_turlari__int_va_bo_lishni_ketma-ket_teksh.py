a = input()
b = input()
try:
    x = int(a)
    y = int(b)
    print(x // y)
except ValueError:
    print('BAD')
except ZeroDivisionError:
    print('DIV0')
