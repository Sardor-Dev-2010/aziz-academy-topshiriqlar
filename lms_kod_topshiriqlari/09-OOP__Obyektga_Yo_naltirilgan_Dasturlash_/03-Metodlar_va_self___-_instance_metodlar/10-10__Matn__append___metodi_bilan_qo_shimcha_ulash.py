import sys
class Text:
    def __init__(self, base):
        self.base = base
    def append(self, suffix):
        self.base = self.base + suffix

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    base, suffix = lines[0], lines[1]
    if not base or not suffix: raise ValueError
    obj = Text(base)
    obj.append(suffix)
    print(obj.base)
except (ValueError, IndexError):
    print('BAD')
