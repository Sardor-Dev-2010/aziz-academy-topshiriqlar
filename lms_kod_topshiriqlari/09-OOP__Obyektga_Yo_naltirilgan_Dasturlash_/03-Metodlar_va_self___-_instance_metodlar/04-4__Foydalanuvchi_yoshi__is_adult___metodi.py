import sys
class User:
    def __init__(self, name, age):
        self.name, self.age = name, age
    def is_adult(self):
        return self.age >= 18

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    name, age = lines[0], int(lines[1])
    if not name or not (0 <= age <= 120): raise ValueError
    print('ADULT' if User(name, age).is_adult() else 'MINOR')
except (ValueError, IndexError):
    print('BAD')
