def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

ops = {'add': add, 'sub': sub, 'mul': mul}
disp = ops

q = int(input())
for _ in range(q):
    parts = input().split()
    op = parts[0]
    a = int(parts[1])
    b = int(parts[2])
    print(disp[op](a, b))