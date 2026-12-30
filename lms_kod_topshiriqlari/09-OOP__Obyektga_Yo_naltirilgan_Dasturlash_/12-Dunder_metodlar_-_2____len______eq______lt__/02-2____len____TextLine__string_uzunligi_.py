import sys
class TextLine:
    def __init__(self, s): self.s = s.strip()
    def __len__(self): return len(self.s)
s = sys.stdin.read().strip()
print(len(TextLine(s)) if s else 'BAD')
