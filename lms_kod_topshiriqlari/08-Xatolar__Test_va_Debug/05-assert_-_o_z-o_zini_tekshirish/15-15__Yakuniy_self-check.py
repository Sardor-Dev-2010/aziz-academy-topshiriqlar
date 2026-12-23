age = int(input())
password = input()
try:
    assert age >= 18
    assert len(password) >= 6
    print('ACCEPT')
except AssertionError:
    print('REJECT')
