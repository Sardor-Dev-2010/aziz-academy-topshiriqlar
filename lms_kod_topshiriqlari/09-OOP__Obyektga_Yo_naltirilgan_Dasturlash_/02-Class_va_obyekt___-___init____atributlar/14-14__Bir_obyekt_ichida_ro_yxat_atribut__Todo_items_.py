import sys
class Todo:
    def __init__(self):
        self.items = []
    def add(self, item):
        s = item.strip()
        if not s: raise ValueError
        self.items.append(s)

try:
    lines = sys.stdin.read().splitlines()
    n = int(lines[0].strip())
    if n < 0: raise ValueError
    t = Todo()
    for i in range(1, 1 + n):
        t.add(lines[i])
    t.add(lines[1 + n])
    print(len(t.items))
except (ValueError, IndexError):
    print('BAD')
