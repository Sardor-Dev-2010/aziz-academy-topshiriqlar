import sys
class Username:
    def __init__(self, name): self.name = name.strip()
    def __eq__(self, other): return self.name.lower() == other.name.lower()
try:
    t=sys.stdin.read().split(); u1,u2=t[0],t[1]
    if not u1.strip() or not u2.strip(): raise ValueError
    print('YES' if Username(u1)==Username(u2) else 'NO')
except (ValueError, IndexError): print('BAD')
