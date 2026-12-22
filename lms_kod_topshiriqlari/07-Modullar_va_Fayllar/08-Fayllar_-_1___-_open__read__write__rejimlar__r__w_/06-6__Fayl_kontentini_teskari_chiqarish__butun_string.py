s = input()
with open('task6.txt', 'w') as f:
    f.write(s)
with open('task6.txt') as f:
    t = f.read()
print(t[::-1])
