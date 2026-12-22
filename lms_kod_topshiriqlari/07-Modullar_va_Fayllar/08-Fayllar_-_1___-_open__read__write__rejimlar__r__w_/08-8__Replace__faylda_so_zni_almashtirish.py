s = input()
old = input()
new = input()
with open('task8.txt', 'w') as f:
    f.write(s)
with open('task8.txt') as f:
    data = f.read()
print(data.replace(old, new))
