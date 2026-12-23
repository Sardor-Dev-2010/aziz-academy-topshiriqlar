s = input()
try:
    if s.strip() == '':
        raise ValueError
    print('OK')
except ValueError:
    print('EMPTY')
