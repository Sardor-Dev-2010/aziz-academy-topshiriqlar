s = input()
b = s.encode('utf-8')
back = b.decode('utf-8')
print('YES' if back == s else 'NO')
