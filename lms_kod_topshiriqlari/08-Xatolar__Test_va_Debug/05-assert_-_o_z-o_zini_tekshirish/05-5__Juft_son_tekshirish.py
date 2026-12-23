n = int(input())
try:
    assert n % 2 == 0
    print('EVEN')
except AssertionError:
    print('ODD')
