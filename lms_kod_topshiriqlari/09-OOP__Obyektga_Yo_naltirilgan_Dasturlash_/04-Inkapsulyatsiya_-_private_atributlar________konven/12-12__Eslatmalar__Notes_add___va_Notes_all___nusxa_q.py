import sys
class Notes:
    def __init__(self): self._notes = []
    def add(self, note): self._notes.append(note)
    def all(self): return self._notes.copy()

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines()]
    n = int(lines[0])
    if n < 0: raise ValueError
    notes = [lines[i] for i in range(1, 1 + n)]
    if any(not x for x in notes): raise ValueError
    obj = Notes()
    for x in notes: obj.add(x)
    items = obj.all()
    print('|'.join(items) if items else 'NONE')
except (ValueError, IndexError): print('BAD')
