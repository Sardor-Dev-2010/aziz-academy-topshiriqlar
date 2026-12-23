a = input()
b = input()
try:
    r = float(a) / float(b)
except ValueError:
    print('BAD')
except ZeroDivisionError:
    print('DIV0')
else:
    print(f'{r:.2f}')
