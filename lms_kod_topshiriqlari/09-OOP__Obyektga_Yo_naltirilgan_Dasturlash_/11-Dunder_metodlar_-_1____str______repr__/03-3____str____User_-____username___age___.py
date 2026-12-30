import sys
class User:
    def __init__(self, username, age): self.username, self.age = username, age
    def __str__(self): return f'{self.username}({self.age})'
try:
    t=sys.stdin.read().split(); name, age = t[0].strip(), int(t[1])
    if not name or not (0 <= age <= 120): raise ValueError
    print(User(name, age))
except (ValueError, IndexError): print('BAD')
