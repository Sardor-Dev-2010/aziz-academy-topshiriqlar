def dispatch(command, *args):
    a = int(args[0])
    b = int(args[1])
    if command == "add":
        return a + b
    if command == "mul":
        return a * b
    if command == "pow":
        return a ** b
    return 0

n = int(input())
for _ in range(n):
    parts = input().split()
    print(dispatch(parts[0], *parts[1:]))