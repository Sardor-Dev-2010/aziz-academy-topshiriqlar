import sys
lines = sys.stdin.read().splitlines()
n = int(lines[0])
counter = 0
def do(cmd):
    global counter
    if cmd == 'inc':
        counter += 1
    else:
        counter = 0
    print(counter)
for i in range(n):
    do(lines[1 + i])