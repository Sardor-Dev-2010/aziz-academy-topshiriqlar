s = input()
try:
    s.encode('ascii')
    print('OK')
except UnicodeEncodeError:
    print('ENCODE_ERROR')
