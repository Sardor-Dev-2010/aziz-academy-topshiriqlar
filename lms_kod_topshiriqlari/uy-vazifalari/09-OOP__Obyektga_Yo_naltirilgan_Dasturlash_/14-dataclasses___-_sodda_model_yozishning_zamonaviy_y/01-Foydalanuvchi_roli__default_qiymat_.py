import sys
from dataclasses import dataclass
@dataclass
class User:
    name: str
    role: str = 'user'
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
for i in range(n):
    p=lines[1+i].split()
    u=User(p[0], p[1]) if len(p)>1 else User(p[0])
    print(f'{u.name}: {u.role}')
