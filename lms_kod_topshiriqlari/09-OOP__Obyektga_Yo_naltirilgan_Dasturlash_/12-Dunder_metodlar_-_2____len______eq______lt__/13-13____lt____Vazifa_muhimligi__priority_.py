import sys
class Task:
    def __init__(self, priority): self.priority = priority
    def __lt__(self, other): return self.priority < other.priority
try:
    t=sys.stdin.read().split(); p1,p2=int(t[0]),int(t[1])
    if not (1<=p1<=5 and 1<=p2<=5): raise ValueError
    print('LT' if Task(p1)<Task(p2) else 'GE')
except (ValueError, IndexError): print('BAD')
