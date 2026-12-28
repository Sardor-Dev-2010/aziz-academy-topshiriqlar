import sys
class Todo:
    def __init__(self):
        self.items = []
    def add(self, item):
        self.items.append(item)

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines()]
    n = int(lines[0])
    if n < 0: raise ValueError
    items = [lines[i] for i in range(1, 1 + n)]
    new = lines[1 + n]
    if any(not x for x in items) or not new: raise ValueError
    todo = Todo()
    for x in items: todo.add(x)
    todo.add(new)
    print(todo.items[-1])
except (ValueError, IndexError):
    print('BAD')
