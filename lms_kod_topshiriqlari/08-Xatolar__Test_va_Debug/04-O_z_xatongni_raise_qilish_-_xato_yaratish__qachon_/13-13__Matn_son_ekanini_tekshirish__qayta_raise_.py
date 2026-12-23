s = input()
try:
    try:
        float(s)
    except ValueError:
        raise
    print('OK')
except ValueError:
    print('BAD')
