import sys
from dataclasses import dataclass
@dataclass
class Book:
    title: str
    author: str
    year: int
title, author, year = sys.stdin.read().split()
b = Book(title, author, int(year))
print(f'{b.title} - {b.author} ({b.year})')
