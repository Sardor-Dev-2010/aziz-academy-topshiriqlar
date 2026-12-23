email = input()
try:
    assert '@' in email
    print('OK')
except AssertionError:
    print('BAD')
