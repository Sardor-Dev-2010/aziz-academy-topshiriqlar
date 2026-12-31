a = input()
b = input()
try:
    x = int(a)
    y = int(b)
    x + y
except ValueError:
    print('BAD')
except TypeError:
    print('TYPE')
else:
    print('OK')
