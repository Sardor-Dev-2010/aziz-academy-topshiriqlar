op = input().strip()
try:
    assert op in ('ADD', 'SUB')
    print('OK')
except AssertionError:
    print('OPERR')
