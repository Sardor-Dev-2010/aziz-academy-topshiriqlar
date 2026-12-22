s = input()
with open('task11.txt', 'w') as f:
    f.write(s)
with open('task11.txt') as f:
    print(f.read().upper())
