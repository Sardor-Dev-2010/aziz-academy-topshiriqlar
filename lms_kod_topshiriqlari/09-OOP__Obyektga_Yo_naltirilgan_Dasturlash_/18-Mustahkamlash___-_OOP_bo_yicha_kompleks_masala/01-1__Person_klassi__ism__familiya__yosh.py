import sys
class Person:
    def __init__(self, first, last, age): self.first, self.last, self.age = first, last, age
try:
    lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    age=int(lines[2])
    if not (0<=age<=120): raise ValueError
    p=Person(lines[0], lines[1], age)
    print(f'{p.first} {p.last} ({p.age})')
except (ValueError, IndexError): print('BAD')
