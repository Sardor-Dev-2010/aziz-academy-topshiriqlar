import sys
from dataclasses import dataclass
@dataclass
class User:
    username: str
    age: int
u, a = sys.stdin.read().split()
print(repr(User(u, int(a))))
