import sys
class Kitob:
    def __init__(self, nom, yil): self.nom, self.yil = nom, yil
    def __str__(self): return f'{self.nom} ({self.yil})'
    def __repr__(self): return f"Kitob('{self.nom}', {self.yil})"
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
k=Kitob(lines[0], int(lines[1]))
print(str(k)); print(repr(k))
