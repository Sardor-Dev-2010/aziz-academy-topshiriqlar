email = input()
try:
    if '@' not in email:
        raise ValueError
    print('OK')
except ValueError:
    print('BAD')
