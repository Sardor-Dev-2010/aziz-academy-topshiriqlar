import sys
lines = sys.stdin.read().splitlines()
n = int(lines[0])
stack = []
def do(cmd):
    parts = cmd.split()
    if parts[0] == 'push':
        stack.append(int(parts[1]))
    elif stack:
        print(stack[-1])
    else:
        print('NONE')
for i in range(n):
    do(lines[1 + i])