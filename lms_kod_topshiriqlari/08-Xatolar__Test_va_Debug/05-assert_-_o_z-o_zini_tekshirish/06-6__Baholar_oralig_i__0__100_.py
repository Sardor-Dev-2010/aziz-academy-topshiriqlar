score = int(input())
try:
    assert 0 <= score <= 100
    print('OK')
except AssertionError:
    print('OUT')
