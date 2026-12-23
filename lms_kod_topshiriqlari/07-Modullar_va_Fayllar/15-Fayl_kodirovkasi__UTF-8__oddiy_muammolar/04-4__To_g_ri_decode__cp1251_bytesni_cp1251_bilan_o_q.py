s = input()
with open('enc4.bin', 'wb') as f:
    f.write(s.encode('cp1251'))
with open('enc4.bin', 'rb') as f:
    data = f.read()
print(data.decode('cp1251'))
