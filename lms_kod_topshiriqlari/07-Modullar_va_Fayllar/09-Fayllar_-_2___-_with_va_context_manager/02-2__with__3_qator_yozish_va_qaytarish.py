lines = [input() for _ in range(3)]
with open('w2.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
with open('w2.txt') as f:
    content = f.read()
print(content.rstrip('\n'))
