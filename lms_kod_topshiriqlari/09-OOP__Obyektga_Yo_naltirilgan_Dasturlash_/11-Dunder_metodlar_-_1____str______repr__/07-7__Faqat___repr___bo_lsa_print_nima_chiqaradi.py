import sys
class Tag:
    def __init__(self, name): self.name = name
    def __repr__(self): return f"Tag('{self.name}')"
name = sys.stdin.read().strip()
print(Tag(name) if name else 'BAD')
