import sys
class Inventory:
    def __init__(self):
        self.items = []
    def remove(self, target):
        if target in self.items:
            self.items.remove(target)
            return True
        return False

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines()]
    n = int(lines[0])
    if n < 0: raise ValueError
    names = [lines[i] for i in range(1, 1 + n)]
    target = lines[1 + n]
    if any(not x for x in names) or not target: raise ValueError
    inv = Inventory()
    inv.items = names
    print('REMOVED' if inv.remove(target) else 'NOTFOUND')
except (ValueError, IndexError):
    print('BAD')
