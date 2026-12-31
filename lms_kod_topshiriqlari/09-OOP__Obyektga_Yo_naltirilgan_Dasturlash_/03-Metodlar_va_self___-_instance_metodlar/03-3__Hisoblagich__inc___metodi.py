import sys
class Counter:
    def __init__(self, start):
        self.value = start
    def inc(self):
        self.value += 1

try:
    t = sys.stdin.read().split()
    start, n = int(t[0]), int(t[1])
    if n < 0: raise ValueError
    c = Counter(start)
    for _ in range(n): c.inc()
    print(c.value)
except (ValueError, IndexError):
    print('BAD')
