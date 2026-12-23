n = int(input())
try:
    assert n >= 10
    print('OK')
except AssertionError:
    print('SMALL')
