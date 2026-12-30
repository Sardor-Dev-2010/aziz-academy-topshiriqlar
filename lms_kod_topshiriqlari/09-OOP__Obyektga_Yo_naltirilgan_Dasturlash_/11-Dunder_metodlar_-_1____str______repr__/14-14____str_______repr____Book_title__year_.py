import sys
class Book:
    def __init__(self, title, year): self.title, self.year = title, year
    def __str__(self): return f'{self.title} ({self.year})'
    def __repr__(self): return f'Book(title={repr(self.title)}, year={self.year})'
try:
    lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    title, year = lines[0], int(lines[1])
    if not title or not (0 <= year <= 2100): raise ValueError
    b = Book(title, year)
    print(str(b)); print(repr(b))
except (ValueError, IndexError): print('BAD')
