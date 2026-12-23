s = input()
with open('enc1.txt', 'w', encoding='utf-8') as f:
    f.write(s)
with open('enc1.txt', 'r', encoding='utf-8') as f:
    print(f.read())
