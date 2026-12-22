s = input()
with open('task5.txt', 'w') as f:
    f.write(s)
with open('task5.txt') as f:
    t = f.read()
print(len(t.split()))
