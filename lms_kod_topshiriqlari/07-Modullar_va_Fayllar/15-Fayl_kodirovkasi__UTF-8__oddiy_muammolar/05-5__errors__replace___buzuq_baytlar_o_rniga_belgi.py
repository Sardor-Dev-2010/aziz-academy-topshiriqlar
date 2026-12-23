s = input()
data = s.encode('cp1251')
print(data.decode('utf-8', errors='replace'))
