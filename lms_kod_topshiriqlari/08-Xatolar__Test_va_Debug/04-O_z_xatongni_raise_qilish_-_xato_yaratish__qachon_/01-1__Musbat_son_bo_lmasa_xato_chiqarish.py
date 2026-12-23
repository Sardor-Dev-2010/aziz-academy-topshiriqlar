n = int(input())
try:
    if n <= 0:
        raise ValueError
    print('OK')
except ValueError:
    print('ERROR')
