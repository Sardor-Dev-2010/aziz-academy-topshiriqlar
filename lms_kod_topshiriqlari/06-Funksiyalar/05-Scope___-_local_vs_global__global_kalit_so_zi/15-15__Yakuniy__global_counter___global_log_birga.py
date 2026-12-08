import sys
lines = sys.stdin.read().splitlines()
n = int(lines[0])
count = 0
logs = []
def add(w):
    global count, logs
    count += 1
    logs.append(w)
for i in range(n):
    add(lines[1 + i])
print('count=%d, logs=%d' % (count, len(logs)))