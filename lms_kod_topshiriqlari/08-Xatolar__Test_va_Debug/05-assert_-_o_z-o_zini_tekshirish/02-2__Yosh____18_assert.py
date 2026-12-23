age = int(input())
try:
    assert age >= 18
    print('ALLOWED')
except AssertionError:
    print('DENIED')
