s1 = input()
s2 = input()
with open('task12.txt', 'w') as f:
    f.write(s1 + ' ' + s2)
with open('task12.txt') as f:
    print(len(f.read()))
