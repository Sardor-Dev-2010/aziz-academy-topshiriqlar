n = int(input())
try:
    assert n > 0
    print('OK')
except AssertionError:
    print('ERROR')
