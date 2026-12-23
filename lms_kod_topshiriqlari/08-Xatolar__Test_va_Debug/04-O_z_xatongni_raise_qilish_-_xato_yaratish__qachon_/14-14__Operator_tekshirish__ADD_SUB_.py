op = input().strip()
try:
    if op not in ('ADD', 'SUB'):
        raise ValueError
    print('OK')
except ValueError:
    print('OPERR')
