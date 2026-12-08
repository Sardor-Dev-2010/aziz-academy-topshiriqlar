def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return None
    return a / b

n = int(input())
for _ in range(n):
    parts = input().split()
    op = parts[0]
    a = int(parts[1])
    b = int(parts[2])
    if op == "add":
        print(add(a, b))
    elif op == "sub":
        print(sub(a, b))
    elif op == "mul":
        print(mul(a, b))
    else:
        r = div(a, b)
        if r is None:
            print("ERROR")
        else:
            print("%.2f" % r)