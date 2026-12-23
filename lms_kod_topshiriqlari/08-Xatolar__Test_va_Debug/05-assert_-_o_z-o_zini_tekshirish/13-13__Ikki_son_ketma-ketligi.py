a = int(input())
b = int(input())
try:
    assert b > a
    print('OK')
except AssertionError:
    print('ERROR')
