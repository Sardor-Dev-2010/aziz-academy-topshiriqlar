n = int(input())
items = [input() for _ in range(n)]
try:
    assert n > 0
    print('OK')
except AssertionError:
    print('EMPTY')
