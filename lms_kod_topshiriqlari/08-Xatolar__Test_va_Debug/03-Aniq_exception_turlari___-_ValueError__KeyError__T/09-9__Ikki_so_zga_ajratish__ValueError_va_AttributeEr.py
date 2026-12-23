s = input() or None
try:
    a, b = s.split()
except AttributeError:
    print('TYPE')
except ValueError:
    print('BAD')
else:
    print(a + '|' + b)
