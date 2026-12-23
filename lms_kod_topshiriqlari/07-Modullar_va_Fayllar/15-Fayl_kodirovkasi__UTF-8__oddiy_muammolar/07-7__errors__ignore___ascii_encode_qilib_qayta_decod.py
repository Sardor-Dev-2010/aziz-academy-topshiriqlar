s = input()
b = s.encode('ascii', errors='ignore')
print(b.decode('ascii'))
