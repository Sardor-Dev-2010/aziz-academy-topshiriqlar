import sys
class User:
    def __init__(self, username, age): self.username, self.age = username, age
    def __repr__(self): return f"User(username='{self.username}', age={self.age})"
try:
    t=sys.stdin.read().split(); name, age = t[0].strip(), int(t[1])
    if not name or not (0 <= age <= 120): raise ValueError
    print(repr(User(name, age)))
except (ValueError, IndexError): print('BAD')
