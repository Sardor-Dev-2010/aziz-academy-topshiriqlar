s = input()
with open('enc15.txt', 'w', encoding='utf-8') as f:
    f.write(s)
with open('enc15.txt', 'r', encoding='utf-8') as f:
    content = f.read()
print(len(content))
