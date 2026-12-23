mode = input().strip()
text = input()
if mode == 'utf8':
    with open('enc14.txt', 'w', encoding='utf-8') as f:
        f.write(text)
else:
    with open('enc14.txt', 'wb') as f:
        f.write(text.encode('cp1251'))
with open('enc14.txt', 'rb') as f:
    raw = f.read()
result = None
try:
    result = raw.decode('utf-8')
except UnicodeDecodeError:
    result = None
if result != text:
    result = raw.decode('cp1251')
print(result)
